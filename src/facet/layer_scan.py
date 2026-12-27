"""Layer-group quantization sensitivity analysis & mixed-precision recovery (v0.4.0).

Pure-stdlib ranking/reporting helpers plus lazy-imported GPU runner hook so
`facet` keeps zero runtime dependencies on CPU machines.
"""

from __future__ import annotations

import gc
import json
import re
from pathlib import Path
from typing import Any, Sequence

_FIRST_N_RE = re.compile(r"^first_(\d+)$")
_LAST_N_RE = re.compile(r"^last_(\d+)$")


def expand_skip_groups(
    spec: str | Sequence[str] | None,
    num_layers: int,
    *,
    preserve_lm_head: bool = True,
) -> list[str]:
    """Expand semantic layer-group specs into ``llm_int8_skip_modules`` entries.

    Supports ``embed``, ``lm_head``, ``first_N`` (e.g. ``first_4``), ``middle``,
    ``last_N`` (e.g. ``last_4``), as well as raw module prefixes such as
    ``model.layers.0``. Always appends ``lm_head`` when non-empty and
    ``preserve_lm_head=True`` so transformers does not override its default
    exclusion and quantize tied ``lm_head`` into a broken ``Linear4bit``.
    """
    if not spec:
        return []
    raw_items = [s.strip() for s in spec.split(",")] if isinstance(spec, str) else [str(s).strip() for s in spec]
    items = [it for it in raw_items if it]
    if not items:
        return []

    out: list[str] = []
    for item in items:
        if item == "lm_head":
            out.append("lm_head")
        elif item == "embed":
            out.append("model.embed_tokens")
        elif item == "middle":
            start = max(0, num_layers // 2 - 2)
            end = min(num_layers, num_layers // 2 + 2)
            out.extend(f"model.layers.{i}" for i in range(start, end))
        elif (m := _FIRST_N_RE.match(item)) is not None:
            n = min(int(m.group(1)), num_layers)
            out.extend(f"model.layers.{i}" for i in range(n))
        elif (m := _LAST_N_RE.match(item)) is not None:
            n = min(int(m.group(1)), num_layers)
            out.extend(f"model.layers.{i}" for i in range(max(0, num_layers - n), num_layers))
        else:
            out.append(item)

    if preserve_lm_head and "lm_head" not in out:
        out.append("lm_head")
    return list(dict.fromkeys(out))


def summarize_layer_sensitivity(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rank quantized layer groups by KL recovery when restored to FP16."""
    ranked = sorted(rows, key=lambda r: float(r.get("kl_drop", 0.0)), reverse=True)
    total_drop = sum(max(0.0, float(r.get("kl_drop", 0.0))) for r in ranked)
    out: list[dict[str, Any]] = []
    for idx, row in enumerate(ranked, start=1):
        drop = float(row.get("kl_drop", 0.0))
        entry: dict[str, Any] = {
            "rank": idx,
            "group": str(row["group"]),
            "baseline_kl": round(float(row.get("baseline_kl", 0.0)), 6),
            "restored_kl": round(float(row.get("restored_kl", 0.0)), 6),
            "kl_drop": round(drop, 6),
            "recovery_share_pct": round((max(0.0, drop) / total_drop) * 100.0, 1) if total_drop > 0 else 0.0,
            "extra_vram_mb": round(float(row.get("extra_vram_mb", 0.0)), 1),
        }
        if "base_vram_mb" in row:
            entry["base_vram_mb"] = round(float(row["base_vram_mb"]), 1)
        if "restored_vram_mb" in row:
            entry["restored_vram_mb"] = round(float(row["restored_vram_mb"]), 1)
        out.append(entry)
    return out


def render_layer_report_md(rows: Sequence[dict[str, Any]], *, title: str = "facet Layer Sensitivity") -> str:
    ranked = summarize_layer_sensitivity(rows)
    lines = [
        f"# {title}",
        "",
        "| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in ranked:
        lines.append(
            f"| {r['rank']} | `{r['group']}` | {r['baseline_kl']:.4f} | {r['restored_kl']:.4f} | "
            f"**{r['kl_drop']:+.4f}** | {r['recovery_share_pct']:.1f}% | +{r['extra_vram_mb']:.0f} MB |"
        )
    lines.extend(
        [
            "",
            "> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.",
        ]
    )
    return "\n".join(lines) + "\n"


def save_layer_report(
    rows: Sequence[dict[str, Any]],
    out_path: str | Path,
    *,
    fmt: str = "md",
    title: str = "facet Layer Sensitivity",
) -> None:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        content = json.dumps(summarize_layer_sensitivity(rows), ensure_ascii=False, indent=2) + "\n"
    else:
        content = render_layer_report_md(rows, title=title)
    dest.write_text(content, encoding="utf-8")


def render_recovery_report_md(
    rows: Sequence[dict[str, Any]],
    *,
    title: str = "facet Mixed-Precision Recovery Report",
) -> str:
    """Render a side-by-side comparison of uniform vs mixed-precision quantized runs."""
    lines = [
        f"# {title}",
        "",
        "| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in rows:
        d_kl = r.get("kl_delta_pct")
        d_kl_s = f"{d_kl:+.1f}%" if d_kl is not None else "—"
        d_fl = r.get("flip_delta_pp")
        d_fl_s = f"{d_fl:+.2f} pp" if d_fl is not None else "—"
        acc = r.get("free_gen_acc")
        acc_s = f"{acc * 100:.1f}%" if acc is not None else "—"
        d_vram = r.get("extra_vram_mb")
        d_vram_s = f"+{d_vram:.0f} MB" if d_vram is not None and d_vram > 0 else (f"{d_vram:.0f} MB" if d_vram is not None else "—")
        lines.append(
            f"| `{r['model']}` | `{r['config']}` | {r['mean_kl']:.4f} | {d_kl_s} | {r['p95_kl']:.4f} | "
            f"{r['max_kl']:.2f} | {r['flip_rate'] * 100:.2f}% ({r['flips']}) | {d_fl_s} | {acc_s} | "
            f"{r['vram_mb']:.0f} MB | {d_vram_s} |"
        )
    return "\n".join(lines) + "\n"


def run_layer_scan_hf(
    model_id: str,
    baseline_trace: str | Path,
    *,
    groups: Sequence[str] = ("embed", "first_4", "middle", "last_4", "lm_head"),
    precision: str = "nf4",
    max_prompts: int = 24,
    trust_remote_code: bool = False,
) -> list[dict[str, Any]]:
    """Estimate KL recovery & static weight VRAM delta when keeping one group in FP16.

    Imports torch/transformers lazily. Calls ``gc.collect()`` before every reload
    so allocator readings reflect only the active model.
    """
    try:
        import torch
        from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    except ImportError as exc:
        raise RuntimeError("GPU dependencies required: pip install -e '.[gpu]'") from exc

    from facet.divergence import compare_token
    from facet.schemas import TokenStep, load_traces

    base_traces = load_traces(baseline_trace)[:max_prompts]
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=trust_remote_code)
    num_layers = int(
        getattr(AutoConfig.from_pretrained(model_id, trust_remote_code=trust_remote_code), "num_hidden_layers", 28)
    )

    def _make_bnb_config(skip_modules: list[str] | None = None):
        extra = (
            {"llm_int8_skip_modules": list(dict.fromkeys([*skip_modules, "lm_head"]))}
            if skip_modules
            else {}
        )
        if precision == "int8":
            return BitsAndBytesConfig(load_in_8bit=True, **extra)
        return BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
            **extra,
        )

    def _mean_kl_for_skip(skip_modules: list[str]) -> tuple[float, float]:
        gc.collect()
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        cfg = _make_bnb_config(skip_modules or None)
        model = AutoModelForCausalLM.from_pretrained(
            model_id, quantization_config=cfg, device_map="auto", trust_remote_code=trust_remote_code
        )
        model.eval()
        weight_vram_mb = torch.cuda.memory_allocated() / (1024 * 1024)
        device = next(model.parameters()).device
        kls: list[float] = []
        with torch.no_grad():
            for tr in base_traces:
                if not tr.tokens or any(t.token_id is None for t in tr.tokens):
                    continue
                prompt_text = tr.prompt
                if getattr(tokenizer, "chat_template", None):
                    prompt_text = tokenizer.apply_chat_template(
                        [{"role": "user", "content": prompt_text}],
                        tokenize=False,
                        add_generation_prompt=True,
                    )
                enc = tokenizer(prompt_text, return_tensors="pt").to(device)
                plen = int(enc["input_ids"].shape[1])
                tids = [int(t.token_id) for t in tr.tokens]
                comb = torch.cat([enc["input_ids"], torch.tensor([tids], device=device)], dim=1)
                logits = model(input_ids=comb).logits[0, plen - 1 : plen - 1 + len(tids)]
                probs = torch.softmax(logits.float(), dim=-1)
                for pos, bt in enumerate(tr.tokens):
                    vals, idxs = torch.topk(probs[pos], k=5)
                    ct = TokenStep(
                        pos=pos,
                        token=tokenizer.decode([tids[pos]]),
                        token_id=tids[pos],
                        prob=float(probs[pos, tids[pos]].item()),
                        top_k=[
                            {"token": tokenizer.decode([int(i)]), "prob": float(v)}
                            for v, i in zip(vals.tolist(), idxs.tolist())
                        ],
                    )
                    kls.append(compare_token(bt, ct)["kl"])
        del model
        gc.collect()
        torch.cuda.empty_cache()
        return (sum(kls) / len(kls) if kls else 0.0), weight_vram_mb

    base_kl, base_vram = _mean_kl_for_skip([])
    rows: list[dict[str, Any]] = []
    for g in groups:
        skips = expand_skip_groups(g, num_layers)
        if not skips:
            continue
        r_kl, r_vram = _mean_kl_for_skip(skips)
        rows.append(
            {
                "group": g,
                "baseline_kl": base_kl,
                "restored_kl": r_kl,
                "kl_drop": base_kl - r_kl,
                "base_vram_mb": base_vram,
                "restored_vram_mb": r_vram,
                "extra_vram_mb": max(0.0, r_vram - base_vram),
            }
        )
    return summarize_layer_sensitivity(rows)
