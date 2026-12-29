"""Automated quantization collapse diagnosis & actionable recovery prescriptions."""

from __future__ import annotations

from collections import Counter

from facet.matrix import classify_flip


def _severity_label(mean_kl: float, flip_rate: float) -> str:
    if mean_kl >= 1.0 or flip_rate >= 0.30:
        return "COLLAPSED"
    if mean_kl >= 0.15 or flip_rate >= 0.05:
        return "DEGRADED"
    if mean_kl >= 0.05 or flip_rate >= 0.02:
        return "MILD"
    return "HEALTHY"


def _collect_flip_taxonomy(comp: dict) -> tuple[int, list[dict]]:
    counts: Counter[str] = Counter()
    for p in comp.get("prompts", []):
        for tok in p.get("tokens", []):
            if tok.get("top1_flip"):
                cand_top = (tok.get("cand_top_k") or [{}])[0]
                cand_tok = str(cand_top.get("token", ""))
                tag = classify_flip(str(tok.get("base_token", "")), cand_tok)
                counts[tag] += 1
    total = sum(counts.values())
    rows = [
        {"pattern": pat, "count": cnt, "share": round(cnt / total, 4) if total else 0.0}
        for pat, cnt in counts.most_common()
    ]
    return total, rows


def diagnose_comparison(
    comp: dict,
    *,
    base_acc: float | None = None,
    cand_acc: float | None = None,
) -> dict:
    """Analyze a `compare_runs` dict and produce severity, findings, and prescriptions."""
    s = comp.get("summary", {})
    lb = comp.get("labels", {})
    model = str(lb.get("model", "unknown"))
    base_lbl = str(lb.get("base", "base"))
    cand_lbl = str(lb.get("cand", "cand"))
    cand_low = cand_lbl.lower()

    mean_kl = float(s.get("mean_kl", 0.0))
    p95_kl = float(s.get("p95_kl", 0.0))
    max_kl = float(s.get("max_kl", 0.0))
    flip_rate = float(s.get("top1_flip_rate", 0.0))
    flips = int(s.get("top1_flips", 0))
    total_tokens = int(s.get("total_tokens", 0))

    severity = _severity_label(mean_kl, flip_rate)
    total_tax_flips, flip_taxonomy = _collect_flip_taxonomy(comp)
    tax_map = {row["pattern"]: row for row in flip_taxonomy}

    by_cat = sorted(comp.get("by_category", []), key=lambda c: float(c.get("mean_kl", 0.0)), reverse=True)
    worst_axes = [
        {
            "category": c["category"],
            "mean_kl": round(float(c.get("mean_kl", 0.0)), 6),
            "max_kl": round(float(c.get("max_kl", 0.0)), 4),
            "flip_rate": round(float(c.get("flip_rate", 0.0)), 6),
        }
        for c in by_cat[:2]
    ]

    findings: list[str] = []
    recommendations: list[dict] = []

    if severity == "COLLAPSED":
        findings.append(
            f"Severe collapse detected: Mean KL `{mean_kl:.4f}` nats and Top-1 flip rate `{flip_rate * 100:.2f}%` ({flips}/{total_tokens})."
        )
    elif severity == "DEGRADED":
        findings.append(
            f"Noticeable degradation: Mean KL `{mean_kl:.4f}` nats and Top-1 flip rate `{flip_rate * 100:.2f}%` ({flips}/{total_tokens})."
        )
    elif severity == "MILD":
        findings.append(
            f"Mild quantization drift: Mean KL `{mean_kl:.4f}` nats, Top-1 flip rate `{flip_rate * 100:.2f}%`."
        )
    else:
        findings.append(
            f"Healthy quantization fidelity: Mean KL `{mean_kl:.4f}` nats and Top-1 flip rate `{flip_rate * 100:.2f}%`."
        )

    if worst_axes:
        ax0 = worst_axes[0]
        findings.append(
            f"Most affected axis: `{ax0['category']}` (Mean KL `{ax0['mean_kl']:.4f}`, Max KL `{ax0['max_kl']:.2f}`, Flip `{ax0['flip_rate'] * 100:.2f}%`)."
        )

    acc_drop_pp = None
    if base_acc is not None and cand_acc is not None:
        acc_drop_pp = (base_acc - cand_acc) * 100.0
        findings.append(
            f"Free-gen accuracy shift: `{base_acc * 100:.1f}%` → `{cand_acc * 100:.1f}%` (drop `{acc_drop_pp:+.2f} pp`)."
        )

    # Rule 1: Naive 4-bit KV-cache collapse (simulated `kv_int4` or native llama.cpp `kv_q4`)
    if ("kv_int4" in cand_low or "kv_q4" in cand_low) and "kivi" not in cand_low and mean_kl >= 1.0:
        if "kv_q4" in cand_low:
            recommendations.append(
                {
                    "priority": "P0",
                    "title": "Switch native llama.cpp KV-cache from q4_0 to q8_0",
                    "reason": (
                        "Native 4-bit KV quantization (`-ctk q4_0 -ctv q4_0`) collapses attention on outlier-heavy models; "
                        "`q8_0` preserves full long-context accuracy (`0.0010` KL on Qwen2.5-3B) while still saving real VRAM."
                    ),
                    "command": "llama-server -m model.gguf -fa on -ctk q8_0 -ctv q8_0 -c 8192 -ngl 99",
                }
            )
        else:
            recommendations.append(
                {
                    "priority": "P0",
                    "title": "Switch KV-cache from per-token INT4 to KIVI per-channel Key quantization",
                    "reason": (
                        "Key magnitude outlier channels destroy naive per-token 4-bit KV bins; "
                        "per-channel Key quantization (group_size=32) with optional 4 sink tokens eliminates the collapse."
                    ),
                    "command": (
                        f"facet run-hf --model {model} --prompts ko_longctx --precision fp16 "
                        "--kv-cache int4_kivi_sink --teacher-forcing-from base.jsonl --out out/kv_kivi_tf.jsonl"
                    ),
                }
            )

    # Rule 2: Hidden tail spikes under low Mean KL
    if mean_kl < 0.15 and max_kl >= 8.0 and worst_axes:
        ax_name = worst_axes[0]["category"]
        recommendations.append(
            {
                "priority": "P1",
                "title": f"Guard hidden tail spikes on `{ax_name}` (Max KL `{max_kl:.2f}`)",
                "reason": (
                    f"Low Mean KL (`{mean_kl:.4f}`) masks isolated cliff tokens up to `{max_kl:.2f}` nats. "
                    "Inspect the token diff in `facet xray` and add an axis-level CI gate."
                ),
                "command": f"facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl {ax_name}=0.20",
            }
        )

    # Rule 3: NF4 / INT4 weight degradation -> projection scan + Pareto mixed precision
    is_pure_kv = cand_low.startswith("kv_")
    if mean_kl >= 0.08 and not is_pure_kv and ("nf4" in cand_low or "int4" in cand_low):
        recommendations.append(
            {
                "priority": "P1",
                "title": "Apply projection-level mixed precision (`--keep-fp16`)",
                "reason": (
                    "Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 "
                    "recovers most of the KL drop at a fraction of full-block VRAM overhead."
                ),
                "command": (
                    f"facet layer-scan --model {model} --baseline base.jsonl --preset projections "
                    "--precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500"
                ),
            }
        )

    # Rule 4: Korean particle / byte-fallback / grammar degradation -> KO+EN calibration
    bf_share = tax_map.get("byte_fallback_garble", {}).get("share", 0.0)
    kp_share = tax_map.get("korean_particle", {}).get("share", 0.0)
    grammar_worst = bool(worst_axes and worst_axes[0]["category"] == "grammar" and worst_axes[0]["mean_kl"] >= 0.15)
    if (total_tax_flips > 0 and (bf_share >= 0.10 or kp_share >= 0.10)) or grammar_worst:
        recommendations.append(
            {
                "priority": "P1",
                "title": "Calibrate with balanced KO+EN prompts (`calib_ko_en`)",
                "reason": (
                    f"Korean morphology/byte-fallback errors are elevated (byte_fallback `{bf_share * 100:.1f}%`, "
                    f"korean_particle `{kp_share * 100:.1f}%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`."
                ),
                "command": "facet suites --path calib_ko_en",
            }
        )

    # Rule 5: LLM.int8() degradation -> suggest GGUF Q8_0
    if cand_low == "int8" and mean_kl >= 0.10:
        recommendations.append(
            {
                "priority": "P2",
                "title": "Benchmark `GGUF Q8_0` as a higher-fidelity 8-bit alternative",
                "reason": "In cross-format Korean tests, `llama.cpp Q8_0` delivered 4-5x lower Mean KL than `bitsandbytes LLM.int8()`.",
                "command": (
                    f"facet run-api --backend llama-cpp --base-url http://127.0.0.1:8080 "
                    f"--model {model}-GGUF --precision q8_0 --prompts ko_v2 --out out/q8_0.jsonl"
                ),
            }
        )

    # Rule 6: Healthy -> lock in CI gate
    if severity == "HEALTHY" and not recommendations:
        recommendations.append(
            {
                "priority": "P2",
                "title": "Lock in this baseline with a CI regression gate",
                "reason": "Divergence and flip rate are well within safe deployment thresholds.",
                "command": "facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.05 --max-flip-rate 0.02",
            }
        )
    elif not recommendations:
        recommendations.append(
            {
                "priority": "P2",
                "title": "Inspect worst token flips in the interactive X-ray viewer",
                "reason": "Drill down into specific prompt axes to decide between higher bit-width or targeted FP16 recovery.",
                "command": "facet xray baseline.jsonl candidate.jsonl --autoscore --out out/xray.html",
            }
        )

    return {
        "model": model,
        "base": base_lbl,
        "cand": cand_lbl,
        "severity": severity,
        "summary": {
            "mean_kl": round(mean_kl, 6),
            "p95_kl": round(p95_kl, 6),
            "max_kl": round(max_kl, 4),
            "top1_flip_rate": round(flip_rate, 6),
            "top1_flips": flips,
            "total_tokens": total_tokens,
            "base_acc": round(base_acc, 4) if base_acc is not None else None,
            "cand_acc": round(cand_acc, 4) if cand_acc is not None else None,
            "acc_drop_pp": round(acc_drop_pp, 2) if acc_drop_pp is not None else None,
        },
        "worst_axes": worst_axes,
        "flip_taxonomy": flip_taxonomy[:6],
        "findings": findings,
        "recommendations": recommendations,
    }


def render_diagnose_md(diag: dict, *, title: str = "facet Automated Diagnosis") -> str:
    """Render a `diagnose_comparison` dict into Markdown."""
    sev = diag["severity"]
    badge = {"COLLAPSED": "🚨", "DEGRADED": "⚠️", "MILD": "🟡", "HEALTHY": "✅"}.get(sev, "ℹ️")
    s = diag["summary"]
    lines = [
        f"# {title}",
        "",
        f"- **Severity:** **{badge} {sev}**",
        f"- **Model:** `{diag['model']}` (`{diag['base']}` → `{diag['cand']}`)",
        f"- **Mean / p95 / Max KL:** `{s['mean_kl']:.4f}` / `{s['p95_kl']:.4f}` / `{s['max_kl']:.2f}` nats",
        f"- **Top-1 Flip Rate:** `{s['top1_flip_rate'] * 100:.2f}%` (`{s['top1_flips']}/{s['total_tokens']}`)",
        "",
        "## Findings",
        "",
    ]
    for f in diag["findings"]:
        lines.append(f"- {f}")

    if diag.get("worst_axes"):
        lines += [
            "",
            "## Worst Axes",
            "",
            "| Axis | Mean KL | Max KL | Top-1 Flip Rate |",
            "| --- | ---: | ---: | ---: |",
        ]
        for ax in diag["worst_axes"]:
            lines.append(
                f"| `{ax['category']}` | {ax['mean_kl']:.4f} | {ax['max_kl']:.2f} | {ax['flip_rate'] * 100:.2f}% |"
            )

    if diag.get("flip_taxonomy"):
        lines += [
            "",
            "## Top Flip Patterns",
            "",
            "| Pattern | Count | Share |",
            "| --- | ---: | ---: |",
        ]
        for row in diag["flip_taxonomy"]:
            lines.append(f"| `{row['pattern']}` | {row['count']} | {row['share'] * 100:.1f}% |")

    lines += ["", "## Recommendations", ""]
    for rec in diag["recommendations"]:
        lines.append(f"### [{rec['priority']}] {rec['title']}")
        lines.append("")
        lines.append(rec["reason"])
        lines.append("")
        lines.append("```bash")
        lines.append(rec["command"])
        lines.append("```")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"
