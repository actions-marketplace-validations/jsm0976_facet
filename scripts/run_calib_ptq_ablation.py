#!/usr/bin/env python3
"""Pure-PyTorch AWQ-style KO vs. EN vs. KO+EN calibration ablation (no autoawq/gptqmodel needed).

Measures how Korean, English, and 50:50 mixed KO+EN calibration passages affect
simulated 4-bit post-training quantization (group-128 asymmetric INT4 weight
fake-quantization with activation-aware per-channel scaling, Lin et al. 2024 AWQ):

    s_j = (mean(|X_j|) ** alpha) / max(max_i(|W_{i,j}|), eps) ** (1 - alpha)
    W_hat = Q_g128_asym(W * s) / s

With `--grid-search`, each linear layer searches `alpha in {0.0, 0.2, 0.4, 0.6, 0.8}`
to minimize output MSE on sampled calibration activations (`X_sample @ W^T`), matching
the core AWQ per-layer objective.

Compares 4 variants via exact `token_id`-aligned teacher forcing:
  1. `rtn4`            — uncalibrated group-128 asymmetric INT4 (alpha = 0, s = 1)
  2. `awq-en-128`      — calibrated on `calib_en_128.jsonl`
  3. `awq-ko-128`      — calibrated on `calib_ko_128.jsonl`
  4. `awq-ko-en-128`   — calibrated on `calib_ko_en_128.jsonl` (64 KO + 64 EN)
"""

from __future__ import annotations

import argparse
import gc
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from facet.divergence import compare_runs
from facet.schemas import PromptTrace, TokenStep, load_traces, save_traces


def load_texts(path: Path, max_samples: int = 128) -> list[str]:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [str(r["text"]) for r in rows[:max_samples]]


def fake_quant_group_asym_int4(weight, group_size: int = 128):
    """Group-wise asymmetric INT4 fake-quantization along input features (last dim)."""
    import torch

    orig_dtype = weight.dtype
    w = weight.float()
    out_f, in_f = w.shape
    pad = (group_size - (in_f % group_size)) % group_size
    if pad:
        w = torch.nn.functional.pad(w, (0, pad))
    g = w.view(out_f, -1, group_size)
    w_min = g.amin(dim=-1, keepdim=True)
    w_max = g.amax(dim=-1, keepdim=True)
    scale = (w_max - w_min).clamp(min=1e-8) / 15.0
    q = torch.round((g - w_min) / scale).clamp(0, 15)
    dq = q * scale + w_min
    dq = dq.view(out_f, -1)[:, :in_f]
    return dq.to(orig_dtype)


def _iter_decoder_linears(model):
    """Yield (name, nn.Linear) for decoder block projections (excludes lm_head)."""
    for name, mod in model.named_modules():
        if name.endswith("lm_head"):
            continue
        if mod.__class__.__name__ == "Linear" and ".layers." in name:
            yield name, mod


def collect_activation_stats(
    model,
    tokenizer,
    texts: list[str],
    *,
    max_seq_len: int = 256,
    collect_samples: bool = False,
    sample_passages: int = 32,
    rows_per_passage: int = 8,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Collect per-channel mean(|x|) and optional compact CPU fp16 activation samples."""
    import torch

    device = next(model.parameters()).device
    sums: dict[str, torch.Tensor] = {}
    counts: dict[str, int] = {}
    sample_bufs: dict[str, list[torch.Tensor]] = {}
    state = {"idx": 0}
    handles = []

    def _make_hook(mod_name: str):
        def _hook(_mod, inp, _out):
            x = inp[0].detach()
            flat = x.reshape(-1, x.shape[-1])
            ch_mean = flat.float().abs().mean(dim=0)
            if mod_name not in sums:
                sums[mod_name] = ch_mean
                counts[mod_name] = 1
            else:
                sums[mod_name] += ch_mean
                counts[mod_name] += 1
            if collect_samples and state["idx"] < sample_passages and flat.shape[0] > 0:
                take = min(rows_per_passage, int(flat.shape[0]))
                idxs = torch.linspace(0, flat.shape[0] - 1, steps=take, device=flat.device).long()
                sample_bufs.setdefault(mod_name, []).append(flat[idxs].to(device="cpu", dtype=torch.float16))

        return _hook

    for name, mod in _iter_decoder_linears(model):
        handles.append(mod.register_forward_hook(_make_hook(name)))

    model.eval()
    with torch.no_grad():
        for i, txt in enumerate(texts):
            state["idx"] = i
            enc = tokenizer(txt, return_tensors="pt", truncation=True, max_length=max_seq_len).to(device)
            model(input_ids=enc["input_ids"])

    for h in handles:
        h.remove()

    means = {k: (v / max(1, counts[k])).clamp(min=1e-6) for k, v in sums.items()}
    samples = {k: torch.cat(vs, dim=0) for k, vs in sample_bufs.items()} if collect_samples else {}
    return means, samples


def apply_awq_style_int4(
    model,
    act_means: dict[str, Any] | None,
    *,
    act_samples: dict[str, Any] | None = None,
    alpha: float = 0.5,
    group_size: int = 128,
    grid_alphas: tuple[float, ...] | None = None,
) -> float | None:
    """Apply group-128 asymmetric INT4 fake-quantization with optional AWQ scaling / MSE grid search."""
    import torch

    chosen_alphas: list[float] = []
    with torch.no_grad():
        for name, mod in _iter_decoder_linears(model):
            w = mod.weight.data
            if act_means is None or name not in act_means:
                mod.weight.data.copy_(fake_quant_group_asym_int4(w, group_size=group_size))
                continue

            x_scale = act_means[name].to(device=w.device, dtype=torch.float32)
            w_scale = w.float().abs().amax(dim=0).clamp(min=1e-6)

            def _quant_for_alpha(a: float) -> torch.Tensor:
                if a <= 0.0:
                    return fake_quant_group_asym_int4(w, group_size=group_size)
                s = (x_scale.pow(a) / w_scale.pow(1.0 - a)).clamp(min=1e-3, max=1e3)
                s = s / s.log().mean().exp()
                w_scaled = w.float() * s.unsqueeze(0)
                w_q = fake_quant_group_asym_int4(w_scaled, group_size=group_size)
                return (w_q / s.unsqueeze(0)).to(w.dtype)

            if grid_alphas and act_samples and name in act_samples:
                x_s = act_samples[name].to(device=w.device, dtype=torch.float32)
                w_f = w.float()
                y_ref = x_s @ w_f.t()
                best_mse = float("inf")
                best_a = grid_alphas[0]
                best_w = None
                for a in grid_alphas:
                    cand_w = _quant_for_alpha(a)
                    y_q = x_s @ cand_w.float().t()
                    mse = float((y_ref - y_q).pow(2).mean().item())
                    if mse < best_mse:
                        best_mse = mse
                        best_a = a
                        best_w = cand_w
                chosen_alphas.append(best_a)
                mod.weight.data.copy_(best_w)
            elif alpha <= 0.0:
                mod.weight.data.copy_(fake_quant_group_asym_int4(w, group_size=group_size))
            else:
                chosen_alphas.append(alpha)
                mod.weight.data.copy_(_quant_for_alpha(alpha))

    return (sum(chosen_alphas) / len(chosen_alphas)) if chosen_alphas else None


def eval_teacher_forced(
    model,
    tokenizer,
    base_traces: list[PromptTrace],
    *,
    model_id: str,
    label: str,
    top_k: int = 5,
) -> list[PromptTrace]:
    import torch

    device = next(model.parameters()).device
    out: list[PromptTrace] = []
    model.eval()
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
            comb = torch.cat([enc["input_ids"], torch.tensor([tids], device=device, dtype=torch.long)], dim=1)
            logits = model(input_ids=comb).logits[0, plen - 1 : plen - 1 + len(tids)]
            probs_all = torch.softmax(logits.float(), dim=-1)
            steps: list[TokenStep] = []
            for pos, tid in enumerate(tids):
                probs = probs_all[pos]
                vals, idxs = torch.topk(probs, k=min(top_k, probs.shape[-1]))
                steps.append(
                    TokenStep(
                        pos=pos,
                        token=tokenizer.decode([tid]),
                        token_id=tid,
                        prob=float(probs[tid].item()),
                        top_k=[{"token": tokenizer.decode([int(ix)]), "prob": float(v)} for v, ix in zip(vals.tolist(), idxs.tolist())],
                    )
                )
            out.append(
                PromptTrace(
                    id=tr.id,
                    category=tr.category,
                    model=model_id,
                    precision=label,
                    prompt=tr.prompt,
                    output=tokenizer.decode(tids, skip_special_tokens=True),
                    synthetic=False,
                    expected=tr.expected,
                    tokens=steps,
                    meta={"teacher_forced": True, "ptq": "group128_asym_int4_awq_scale"},
                )
            )
    return out


def render_ablation_md(
    model_id: str,
    results: list[dict[str, Any]],
    *,
    alpha: float,
    group_size: int,
    grid_search: bool,
    grid_alphas: tuple[float, ...],
) -> str:
    axes = ["arithmetic", "citation", "grammar", "json", "long_ctx", "refusal"]
    mode_desc = (
        f"per-layer MSE grid search over `alpha in {list(grid_alphas)}`"
        if grid_search
        else f"fixed `alpha={alpha}`"
    )
    lines = [
        f"# facet Calibration Ablation — `{model_id}`",
        "",
        f"> Method: Pure-PyTorch simulated **group-{group_size} asymmetric INT4** PTQ with AWQ-style activation-aware per-channel scaling ({mode_desc}).",
        "> Evaluated via exact `token_id`-aligned teacher forcing on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts) using matched zero-leakage calibration sets (`calib_en_128.jsonl`, `calib_ko_128.jsonl`, `calib_ko_en_128.jsonl`).",
        "",
        "## Overall",
        "",
        "| Variant | Calibration | Mean α* | Tokens | Mean KL | Δ vs RTN4 | p95 KL | Max KL | Top-1 Flip | Δ Flip |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    rtn_kl = results[0]["summary"]["mean_kl"]
    rtn_flip = results[0]["summary"]["top1_flip_rate"]
    for r in results:
        s = r["summary"]
        d_kl = "—" if r["variant"] == "rtn4" else f"{((s['mean_kl'] - rtn_kl) / max(1e-9, rtn_kl)) * 100:+.1f}%"
        d_fl = "—" if r["variant"] == "rtn4" else f"{(s['top1_flip_rate'] - rtn_flip) * 100:+.2f} pp"
        a_str = f"{r['mean_alpha']:.2f}" if r.get("mean_alpha") is not None else "—"
        lines.append(
            f"| `{r['variant']}` | {r['calib']} | {a_str} | {s['total_tokens']:,} | **{s['mean_kl']:.4f}** | {d_kl} | "
            f"{s['p95_kl']:.4f} | {s['max_kl']:.2f} | {s['top1_flip_rate'] * 100:.2f}% ({s['top1_flips']}) | {d_fl} |"
        )
    lines.extend(["", "## Mean KL by Korean Axis (nats)", ""])
    header = "| Axis | " + " | ".join(f"`{r['variant']}`" for r in results) + " |"
    sep = "| --- | " + " | ".join("---:" for _ in results) + " |"
    lines.extend([header, sep])
    for ax in axes:
        vals = []
        for r in results:
            cat_map = {c["category"]: c["mean_kl"] for c in r["by_category"]}
            vals.append(f"{cat_map.get(ax, 0.0):.4f}")
        lines.append(f"| `{ax}` | " + " | ".join(vals) + " |")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Pure-PyTorch AWQ-style KO vs EN vs KO+EN calibration ablation.")
    ap.add_argument("--model", required=True)
    ap.add_argument("--baseline", required=True, help="FP16 baseline trace JSONL with token_id.")
    ap.add_argument("--calib-ko", default="examples/calib_ko_128.jsonl")
    ap.add_argument("--calib-en", default="examples/calib_en_128.jsonl")
    ap.add_argument("--calib-ko-en", default="examples/calib_ko_en_128.jsonl")
    ap.add_argument("--alpha", type=float, default=0.5)
    ap.add_argument("--grid-search", action="store_true", help="Per-layer MSE grid search over alpha in {0.0,0.2,0.4,0.6,0.8}.")
    ap.add_argument("--group-size", type=int, default=128)
    ap.add_argument("--max-samples", type=int, default=128)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--slug", default=None)
    args = ap.parse_args()

    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = args.slug or args.model.split("/")[-1].lower().replace(".", "-")
    grid_alphas = (0.0, 0.2, 0.4, 0.6, 0.8)

    base_traces = load_traces(args.baseline)
    tokenizer = AutoTokenizer.from_pretrained(args.model, trust_remote_code=False)
    major_minor = tuple(int(x) for x in transformers.__version__.split(".")[:2] if x.isdigit())
    dtype_kw = {"dtype": torch.float16} if major_minor >= (4, 56) else {"torch_dtype": torch.float16}

    def _load_fp16():
        gc.collect()
        torch.cuda.empty_cache()
        return AutoModelForCausalLM.from_pretrained(args.model, device_map="auto", trust_remote_code=False, **dtype_kw)

    print(f"==> [{args.model}] Collecting activation stats on EN, KO & KO+EN ({args.max_samples} each, grid_search={args.grid_search})...")
    model = _load_fp16()
    en_texts = load_texts(Path(args.calib_en), max_samples=args.max_samples)
    ko_texts = load_texts(Path(args.calib_ko), max_samples=args.max_samples)
    mix_path = Path(args.calib_ko_en)
    mix_texts = load_texts(mix_path, max_samples=args.max_samples) if mix_path.exists() else []

    en_stats, en_samples = collect_activation_stats(model, tokenizer, en_texts, collect_samples=args.grid_search)
    ko_stats, ko_samples = collect_activation_stats(model, tokenizer, ko_texts, collect_samples=args.grid_search)
    mix_stats, mix_samples = (
        collect_activation_stats(model, tokenizer, mix_texts, collect_samples=args.grid_search)
        if mix_texts
        else ({}, {})
    )
    del model
    gc.collect()
    torch.cuda.empty_cache()

    variants = [
        ("rtn4", "none (uncalibrated)", None, None, 0.0),
        ("awq-en-128", f"EN ({len(en_texts)} passages)", en_stats, en_samples, args.alpha),
        ("awq-ko-128", f"KO ({len(ko_texts)} passages)", ko_stats, ko_samples, args.alpha),
    ]
    if mix_texts:
        variants.append(("awq-ko-en-128", f"KO+EN ({len(mix_texts)} passages)", mix_stats, mix_samples, args.alpha))

    results: list[dict[str, Any]] = []
    for var_name, calib_desc, stats, samples, alpha in variants:
        print(f"==> [{args.model}] Evaluating {var_name}...")
        m = _load_fp16()
        mean_alpha = apply_awq_style_int4(
            m,
            stats,
            act_samples=samples if args.grid_search else None,
            alpha=alpha,
            group_size=args.group_size,
            grid_alphas=grid_alphas if (args.grid_search and stats is not None) else None,
        )
        tr = eval_teacher_forced(m, tokenizer, base_traces, model_id=args.model, label=var_name)
        tf_path = out_dir / f"{slug}_calib_{var_name}_tf.jsonl"
        save_traces(tr, tf_path)
        comp = compare_runs(base_traces, tr, label_base="fp16", label_cand=var_name)
        results.append(
            {
                "variant": var_name,
                "calib": calib_desc,
                "mean_alpha": round(mean_alpha, 3) if mean_alpha is not None else None,
                "summary": comp["summary"],
                "by_category": comp["by_category"],
            }
        )
        a_info = f"  mean_alpha={mean_alpha:.2f}" if mean_alpha is not None else ""
        print(
            f"    mean_kl={comp['summary']['mean_kl']:.4f}  p95={comp['summary']['p95_kl']:.4f}  "
            f"max={comp['summary']['max_kl']:.2f}  flips={comp['summary']['top1_flip_rate']*100:.2f}%{a_info}"
        )
        del m
        gc.collect()
        torch.cuda.empty_cache()

    md_path = out_dir / f"{slug}_calib_ablation.md"
    json_path = out_dir / f"{slug}_calib_ablation.json"
    md_path.write_text(
        render_ablation_md(
            args.model,
            results,
            alpha=args.alpha,
            group_size=args.group_size,
            grid_search=args.grid_search,
            grid_alphas=grid_alphas,
        ),
        encoding="utf-8",
    )
    json_path.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
