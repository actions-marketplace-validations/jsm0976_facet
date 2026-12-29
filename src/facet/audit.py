"""One-command end-to-end quantization audit pipeline (offline traces or live HF GPU)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Sequence

from facet.diagnose import diagnose_comparison, render_diagnose_md
from facet.divergence import compare_runs
from facet.gate import evaluate_gate, render_gate_md
from facet.matrix import build_matrix, render_matrix_html, render_matrix_md
from facet.schemas import load_traces
from facet.scoring import load_prompts, score_traces
from facet.suites import resolve_suite_path
from facet.xray import render_xray_html


def _slug(label: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", label).strip("_") or "cand"


def _render_compare_md(comp: dict) -> str:
    s = comp["summary"]
    lb = comp["labels"]
    lines = [
        f"# facet compare: `{lb['base']}` → `{lb['cand']}` ({lb['model']})",
        "",
        f"- **Shared prompts:** {s['shared_prompts']} · **Aligned tokens:** {s['total_tokens']}",
        f"- **Mean / p95 / Max KL:** `{s['mean_kl']:.4f}` / `{s['p95_kl']:.4f}` / `{s['max_kl']:.4f}` nats",
        f"- **Top-1 Flip Rate:** `{s['top1_flip_rate'] * 100:.2f}%` (`{s['top1_flips']}/{s['total_tokens']}`)",
        f"- **VRAM:** `{s['base_vram_mb']}` → `{s['cand_vram_mb']}` MB (`-{s['vram_saved_pct']}%`)",
        "",
        "## Breakdown by Category",
        "",
        "| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for c in comp["by_category"]:
        b_acc = f"{c['base_pass_rate'] * 100:.1f}%" if c["base_pass_rate"] is not None else "-"
        c_acc = f"{c['cand_pass_rate'] * 100:.1f}%" if c["cand_pass_rate"] is not None else "-"
        lines.append(
            f"| {c['category']} | {c['count']} | {c['mean_kl']:.4f} | {c['max_kl']:.4f} | "
            f"{c['flip_rate'] * 100:.2f}% | {b_acc} | {c_acc} |"
        )
    return "\n".join(lines) + "\n"


def _render_score_md(summary: dict, path: str) -> str:
    lines = [
        f"# facet score: `{path}`",
        "",
        f"- **Scored:** {summary['passed']}/{summary['total_scored']} (`{summary['accuracy'] * 100:.1f}%`)",
        "",
        "| Category | Passed | Total | Accuracy |",
        "| --- | ---: | ---: | ---: |",
    ]
    for cat, stats in summary["by_category"].items():
        lines.append(f"| {cat} | {stats['passed']} | {stats['count']} | {stats['accuracy'] * 100:.1f}% |")
    if summary["failed_ids"]:
        lines += ["", f"**Failed IDs ({len(summary['failed_ids'])}):** `{', '.join(summary['failed_ids'][:30])}`"]
    return "\n".join(lines) + "\n"


def render_audit_summary_md(audit_result: dict, *, title: str = "facet Audit Report") -> str:
    """Render consolidated Markdown audit summary across all candidates."""
    gate_enabled = bool(audit_result.get("gate_enabled"))
    verdict = "✅ PASS" if audit_result["passed"] else "❌ FAIL"
    lines = [
        f"# {title}",
        "",
        f"- **Overall Verdict:** **{verdict}**" if gate_enabled else "- **Overall Verdict:** Completed (no gate thresholds configured)",
        f"- **Candidates Audited:** {len(audit_result['candidates'])}",
        f"- **Output Directory:** `{audit_result['out_dir']}`",
        "",
        "| Candidate | Mean KL | p95 KL | Max KL | Top-1 Flip | Severity | Gate | Top Recommendation | Artifacts |",
        "| --- | ---: | ---: | ---: | ---: | :---: | :---: | --- | --- |",
    ]
    for row in audit_result["candidates"]:
        gate_str = ("✅ PASS" if row["gate_passed"] else "❌ FAIL") if row["gate_passed"] is not None else "—"
        top_rec = row["top_recommendation"] or "—"
        links = f"[xray]({row['xray_file']}) · [diag]({row['diagnose_file']})"
        if row.get("gate_file"):
            links += f" · [gate]({row['gate_file']})"
        lines.append(
            f"| `{row['label']}` | {row['mean_kl']:.4f} | {row['p95_kl']:.4f} | {row['max_kl']:.2f} | "
            f"{row['flip_rate'] * 100:.2f}% | `{row['severity']}` | {gate_str} | {top_rec} | {links} |"
        )
    lines += [
        "",
        "## Unified Artifacts",
        "",
        "- [Matrix Dashboard (HTML)](matrix.html)",
        "- [Matrix Summary (Markdown)](matrix.md)",
        "- [Audit JSON](audit_summary.json)",
    ]
    return "\n".join(lines) + "\n"


def run_audit(
    out_dir: str | Path,
    *,
    baseline: str | Path | None = None,
    candidates: Sequence[tuple[str, str, str | None]] | None = None,
    model: str | None = None,
    prompts: str | Path | None = None,
    baseline_precision: str = "fp16",
    precisions: Sequence[str] | None = None,
    kv_cache: str = "none",
    keep_fp16: str | None = None,
    max_new_tokens: int = 64,
    trust_remote_code: bool = False,
    label_base: str | None = None,
    kl_threshold: float = 0.25,
    max_mean_kl: float | None = None,
    max_p95_kl: float | None = None,
    max_kl: float | None = None,
    max_flip_rate: float | None = None,
    max_axis_kl: dict[str, float] | None = None,
    max_acc_drop_pp: float | None = None,
    require_significant: bool = False,
    alpha: float = 0.05,
    layer_scans: list[dict] | None = None,
    title: str = "facet Audit Report",
) -> dict:
    """Run end-to-end compare, X-ray, auto-diagnosis, optional CI gate, and matrix dashboard."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    prompt_path = resolve_suite_path(prompts) if prompts else None
    prompt_items = load_prompts(prompt_path) if prompt_path else None

    cand_list: list[tuple[str, str, str | None]] = list(candidates or [])
    base_label = label_base or baseline_precision
    base_path: Path

    if baseline:
        base_path = resolve_suite_path(baseline)
        if not cand_list:
            raise ValueError("Offline audit requires at least one --candidate label=tf.jsonl[,free.jsonl].")
    elif model:
        from facet.runner_hf import run_hf_trace

        if not prompt_path:
            prompt_path = resolve_suite_path("ko_v2")
            prompt_items = load_prompts(prompt_path)
        trace_dir = out / "traces"
        trace_dir.mkdir(parents=True, exist_ok=True)
        base_path = trace_dir / f"baseline_{baseline_precision}.jsonl"
        run_hf_trace(
            model,
            prompt_path,
            base_path,
            precision=baseline_precision,  # type: ignore[arg-type]
            max_new_tokens=max_new_tokens,
            trust_remote_code=trust_remote_code,
        )
        run_precs = list(precisions or ["int8", "nf4"])
        for prec in run_precs:
            lbl = prec if kv_cache == "none" else f"{prec}_kv_{kv_cache}"
            slug = _slug(lbl)
            free_p = trace_dir / f"{slug}_free.jsonl"
            tf_p = trace_dir / f"{slug}_tf.jsonl"
            run_hf_trace(
                model,
                prompt_path,
                free_p,
                precision=prec,  # type: ignore[arg-type]
                max_new_tokens=max_new_tokens,
                keep_fp16=keep_fp16,
                kv_cache=kv_cache,  # type: ignore[arg-type]
                trust_remote_code=trust_remote_code,
            )
            run_hf_trace(
                model,
                prompt_path,
                tf_p,
                precision=prec,  # type: ignore[arg-type]
                teacher_forcing_from=base_path,
                keep_fp16=keep_fp16,
                kv_cache=kv_cache,  # type: ignore[arg-type]
                trust_remote_code=trust_remote_code,
            )
            cand_list.append((lbl, str(tf_p), str(free_p)))
    else:
        raise ValueError("Provide either offline `--baseline` + `--candidate`, or live `--model`.")

    base_traces = load_traces(base_path)
    base_acc: float | None = None
    if any(t.expected for t in base_traces) or prompt_items:
        b_sc = score_traces(base_traces, prompt_items)
        if b_sc["total_scored"] > 0:
            base_acc = float(b_sc["accuracy"])
            (out / "baseline_score.md").write_text(_render_score_md(b_sc, str(base_path)), encoding="utf-8")

    gate_enabled = any(
        v is not None for v in (max_mean_kl, max_p95_kl, max_kl, max_flip_rate, max_axis_kl, max_acc_drop_pp)
    )
    overall_passed = True
    xray_paths: list[Path] = []
    rows: list[dict] = []

    for lbl, tf_spec, free_spec in cand_list:
        slug = _slug(lbl)
        tf_path = resolve_suite_path(tf_spec)
        cand_traces = load_traces(tf_path)
        cand_acc: float | None = None
        score_file: str | None = None
        if free_spec:
            free_path = resolve_suite_path(free_spec)
            free_traces = load_traces(free_path)
            if any(t.expected for t in free_traces) or prompt_items:
                c_sc = score_traces(free_traces, prompt_items)
                if c_sc["total_scored"] > 0:
                    cand_acc = float(c_sc["accuracy"])
                    score_file = f"{slug}_score.md"
                    (out / score_file).write_text(_render_score_md(c_sc, str(free_path)), encoding="utf-8")
        elif any(t.expected for t in cand_traces) or prompt_items:
            c_sc = score_traces(cand_traces, prompt_items)
            if c_sc["total_scored"] > 0:
                cand_acc = float(c_sc["accuracy"])
                score_file = f"{slug}_score.md"
                (out / score_file).write_text(_render_score_md(c_sc, str(tf_path)), encoding="utf-8")

        comp = compare_runs(
            base_traces,
            cand_traces,
            label_base=base_label,
            label_cand=lbl,
            kl_threshold=kl_threshold,
        )
        cmp_md_file = f"{slug}_compare.md"
        cmp_json_file = f"{slug}_compare.json"
        xray_file = f"{slug}_xray.html"
        diag_md_file = f"{slug}_diagnose.md"
        diag_json_file = f"{slug}_diagnose.json"

        (out / cmp_md_file).write_text(_render_compare_md(comp), encoding="utf-8")
        (out / cmp_json_file).write_text(json.dumps(comp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        xray_path = out / xray_file
        xray_path.write_text(render_xray_html(comp, title=f"facet X-ray — {lbl}"), encoding="utf-8")
        xray_paths.append(xray_path)

        diag = diagnose_comparison(comp, base_acc=base_acc, cand_acc=cand_acc)
        (out / diag_md_file).write_text(
            render_diagnose_md(diag, title=f"facet Diagnosis — {lbl}"),
            encoding="utf-8",
        )
        (out / diag_json_file).write_text(json.dumps(diag, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        gate_passed: bool | None = None
        gate_file: str | None = None
        if gate_enabled:
            gate_res = evaluate_gate(
                comp,
                max_mean_kl=max_mean_kl,
                max_p95_kl=max_p95_kl,
                max_kl=max_kl,
                max_flip_rate=max_flip_rate,
                max_axis_kl=max_axis_kl,
                max_acc_drop_pp=max_acc_drop_pp,
                base_acc=base_acc,
                cand_acc=cand_acc,
                require_significant=require_significant,
                alpha=alpha,
            )
            gate_passed = bool(gate_res["passed"])
            if not gate_passed:
                overall_passed = False
            gate_file = f"{slug}_gate.md"
            (out / gate_file).write_text(
                render_gate_md(gate_res, title=f"facet CI Gate — {lbl}"),
                encoding="utf-8",
            )

        s = comp["summary"]
        rows.append(
            {
                "label": lbl,
                "mean_kl": round(float(s["mean_kl"]), 6),
                "p95_kl": round(float(s["p95_kl"]), 6),
                "max_kl": round(float(s["max_kl"]), 4),
                "flip_rate": round(float(s["top1_flip_rate"]), 6),
                "flips": int(s["top1_flips"]),
                "severity": diag["severity"],
                "gate_passed": gate_passed,
                "top_recommendation": diag["recommendations"][0]["title"] if diag["recommendations"] else "",
                "compare_file": cmp_md_file,
                "xray_file": xray_file,
                "diagnose_file": diag_md_file,
                "gate_file": gate_file,
                "score_file": score_file,
            }
        )

    mat = build_matrix(xray_paths)
    (out / "matrix.md").write_text(render_matrix_md(mat), encoding="utf-8")
    (out / "matrix.html").write_text(
        render_matrix_html(mat, title=f"{title} — Matrix", layer_scans=layer_scans),
        encoding="utf-8",
    )

    result = {
        "out_dir": str(out),
        "gate_enabled": gate_enabled,
        "passed": overall_passed,
        "base_acc": base_acc,
        "candidates": rows,
    }
    summary_md = render_audit_summary_md(result, title=title)
    (out / "audit_summary.md").write_text(summary_md, encoding="utf-8")
    (out / "audit_summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result["summary_md"] = summary_md
    return result
