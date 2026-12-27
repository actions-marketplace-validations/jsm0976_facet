"""Layer-group quantization sensitivity analysis (v0.4.0 prep).

Pure-stdlib ranking/reporting helpers plus lazy-imported GPU runner hook so
`facet` keeps zero runtime dependencies on CPU machines.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Sequence


def summarize_layer_sensitivity(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rank quantized layer groups by KL recovery when restored to FP16."""
    ranked = sorted(rows, key=lambda r: float(r.get("kl_drop", 0.0)), reverse=True)
    total_drop = sum(max(0.0, float(r.get("kl_drop", 0.0))) for r in ranked)
    out: list[dict[str, Any]] = []
    for idx, row in enumerate(ranked, start=1):
        drop = float(row.get("kl_drop", 0.0))
        out.append(
            {
                "rank": idx,
                "group": str(row["group"]),
                "baseline_kl": round(float(row.get("baseline_kl", 0.0)), 6),
                "restored_kl": round(float(row.get("restored_kl", 0.0)), 6),
                "kl_drop": round(drop, 6),
                "recovery_share_pct": round((max(0.0, drop) / total_drop) * 100.0, 1) if total_drop > 0 else 0.0,
                "extra_vram_mb": round(float(row.get("extra_vram_mb", 0.0)), 1),
            }
        )
    return out


def render_layer_report_md(rows: Sequence[dict[str, Any]], *, title: str = "facet Layer Sensitivity") -> str:
    ranked = summarize_layer_sensitivity(rows)
    lines = [
        f"# {title}",
        "",
        "| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra VRAM |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in ranked:
        lines.append(
            f"| {r['rank']} | `{r['group']}` | {r['baseline_kl']:.4f} | {r['restored_kl']:.4f} | "
            f"**{r['kl_drop']:+.4f}** | {r['recovery_share_pct']:.1f}% | +{r['extra_vram_mb']:.0f} MB |"
        )
    return "\n".join(lines) + "\n"


def save_layer_report(rows: Sequence[dict[str, Any]], out_path: str | Path, *, fmt: str = "md") -> None:
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        content = json.dumps(summarize_layer_sensitivity(rows), ensure_ascii=False, indent=2) + "\n"
    else:
        content = render_layer_report_md(rows)
    dest.write_text(content, encoding="utf-8")


def run_layer_scan_hf(
    model_id: str,
    baseline_trace: str | Path,
    *,
    groups: Sequence[str] = ("embed", "first_4", "middle", "last_4", "lm_head"),
    precision: str = "nf4",
    max_prompts: int = 24,
    trust_remote_code: bool = False,
) -> list[dict[str, Any]]:
    """Estimate KL recovery when restoring one layer group to FP16 on CUDA.

    Imports torch/transformers lazily. Intended for desktop RTX 4070 SUPER runs.
    """
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    except ImportError as exc:
        raise RuntimeError("GPU dependencies required: pip install -e '.[gpu]'") from exc

    from facet.divergence import compare_token
    from facet.schemas import TokenStep, load_traces

    base_traces = load_traces(baseline_trace)[:max_prompts]
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=trust_remote_code)
    def _make_bnb_config(skip_modules: list[str] | None = None):
        # Always preserve lm_head in FP16; overriding llm_int8_skip_modules without
        # it causes transformers to quantize lm_head into a broken Linear4bit on tied models.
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
        cfg = _make_bnb_config(skip_modules or None)
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        model = AutoModelForCausalLM.from_pretrained(
            model_id, quantization_config=cfg, device_map="auto", trust_remote_code=trust_remote_code
        )
        model.eval()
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
                        top_k=[{"token": tokenizer.decode([int(i)]), "prob": float(v)} for v, i in zip(vals.tolist(), idxs.tolist())],
                    )
                    kls.append(compare_token(bt, ct)["kl"])
        vram = torch.cuda.max_memory_allocated() / (1024 * 1024)
        del model
        torch.cuda.empty_cache()
        return (sum(kls) / len(kls) if kls else 0.0), vram

    base_kl, base_vram = _mean_kl_for_skip([])
    # Probe total layer count from config
    from transformers import AutoConfig

    num_layers = int(getattr(AutoConfig.from_pretrained(model_id, trust_remote_code=trust_remote_code), "num_hidden_layers", 28))
    group_map = {
        "lm_head": ["lm_head"],
        "embed": ["model.embed_tokens"],
        "first_4": [f"model.layers.{i}" for i in range(min(4, num_layers))],
        "middle": [f"model.layers.{i}" for i in range(max(0, num_layers // 2 - 2), min(num_layers, num_layers // 2 + 2))],
        "last_4": [f"model.layers.{i}" for i in range(max(0, num_layers - 4), num_layers)],
    }

    rows: list[dict[str, Any]] = []
    for g in groups:
        skips = group_map.get(g)
        if not skips:
            continue
        r_kl, r_vram = _mean_kl_for_skip(skips)
        rows.append(
            {
                "group": g,
                "baseline_kl": base_kl,
                "restored_kl": r_kl,
                "kl_drop": base_kl - r_kl,
                "extra_vram_mb": max(0.0, r_vram - base_vram),
            }
        )
    return summarize_layer_sensitivity(rows)
