"""Information-theoretic divergence metrics comparing two quantization runs.

Pure Python standard library — zero runtime dependencies.
"""

from __future__ import annotations

import math
from collections import defaultdict
from typing import Any, Mapping, Sequence

from facet.schemas import PromptTrace, TokenStep
from facet.stats import bootstrap_ci, paired_accuracy_test

_OTHER_KEY = "<__other__>"


def _normalize(dist: Mapping[str, float]) -> dict[str, float]:
    total = sum(max(0.0, float(v)) for v in dist.values())
    if total <= 0.0:
        return {}
    return {k: max(0.0, float(v)) / total for k, v in dist.items()}


def _to_dist(step: TokenStep) -> dict[str, float]:
    if step.top_k:
        raw = {str(entry["token"]): max(0.0, float(entry["prob"])) for entry in step.top_k}
    else:
        raw = {step.token: max(0.0, min(1.0, step.prob))}
    mass = sum(raw.values())
    # Preserve leftover probability mass outside top-k explicitly.
    if mass < 1.0 - 1e-9:
        raw[_OTHER_KEY] = 1.0 - mass
    return _normalize(raw)


def align_distributions(
    p_raw: Mapping[str, float],
    q_raw: Mapping[str, float],
    *,
    floor: float = 1e-7,
) -> tuple[dict[str, float], dict[str, float]]:
    """Align two sparse token distributions over their union support with smoothing."""
    keys = set(p_raw) | set(q_raw)
    if not keys:
        return {}, {}
    p = {k: max(floor, float(p_raw.get(k, 0.0))) for k in keys}
    q = {k: max(floor, float(q_raw.get(k, 0.0))) for k in keys}
    return _normalize(p), _normalize(q)


def entropy(dist: Mapping[str, float]) -> float:
    """Shannon entropy in nats."""
    p = _normalize(dist)
    return -sum(v * math.log(v) for v in p.values() if v > 0.0)


def kl_divergence(p_raw: Mapping[str, float], q_raw: Mapping[str, float], *, floor: float = 1e-7) -> float:
    """Compute D_KL(P || Q) in nats over aligned union support."""
    p, q = align_distributions(p_raw, q_raw, floor=floor)
    if not p:
        return 0.0
    return max(0.0, sum(pv * math.log(pv / q[k]) for k, pv in p.items() if pv > 0.0))


def js_divergence(p_raw: Mapping[str, float], q_raw: Mapping[str, float], *, floor: float = 1e-7) -> float:
    """Compute symmetric Jensen-Shannon divergence in nats (bounded in [0, ln 2])."""
    p, q = align_distributions(p_raw, q_raw, floor=floor)
    if not p:
        return 0.0
    m = {k: 0.5 * (p[k] + q[k]) for k in p}
    return 0.5 * (
        sum(pv * math.log(pv / m[k]) for k, pv in p.items() if pv > 0.0)
        + sum(qv * math.log(qv / m[k]) for k, qv in q.items() if qv > 0.0)
    )


def _mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _percentile(values: Sequence[float], q: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, math.floor(len(ordered) * q)))
    return float(ordered[idx])


def compare_token(base_step: TokenStep, cand_step: TokenStep, *, floor: float = 1e-7) -> dict[str, Any]:
    """Compare one token position between baseline (e.g. FP16) and quantized run."""
    p_raw = _to_dist(base_step)
    q_raw = _to_dist(cand_step)
    kl = kl_divergence(p_raw, q_raw, floor=floor)
    js = js_divergence(p_raw, q_raw, floor=floor)
    h_base = entropy(p_raw)
    h_cand = entropy(q_raw)

    base_top = sorted(
        [(k, v) for k, v in p_raw.items() if k != _OTHER_KEY],
        key=lambda x: -x[1],
    )
    cand_top = sorted(
        [(k, v) for k, v in q_raw.items() if k != _OTHER_KEY],
        key=lambda x: -x[1],
    )
    base_top1, base_top1_p = base_top[0] if base_top else (base_step.token, base_step.prob)
    cand_top1, cand_top1_p = cand_top[0] if cand_top else (cand_step.token, cand_step.prob)

    cand_prob_of_base = q_raw.get(base_top1, 0.0)
    cand_rank = next((i + 1 for i, (tok, _) in enumerate(cand_top) if tok == base_top1), None)

    return {
        "pos": base_step.pos,
        "base_token": base_step.token,
        "cand_token": cand_step.token,
        "base_top1": base_top1,
        "base_top1_prob": round(base_top1_p, 6),
        "cand_top1": cand_top1,
        "cand_top1_prob": round(cand_top1_p, 6),
        "cand_prob_of_base_top1": round(cand_prob_of_base, 6),
        "cand_rank_of_base_top1": cand_rank,
        "prob_drop": round(base_top1_p - cand_prob_of_base, 6),
        "top1_flip": base_top1 != cand_top1,
        "kl": round(kl, 6),
        "js": round(js, 6),
        "base_entropy": round(h_base, 6),
        "cand_entropy": round(h_cand, 6),
        "entropy_delta": round(h_cand - h_base, 6),
        "base_top_k": [{"token": k, "prob": round(v, 5)} for k, v in base_top[:5]],
        "cand_top_k": [{"token": k, "prob": round(v, 5)} for k, v in cand_top[:5]],
    }


def compare_runs(
    base_traces: Sequence[PromptTrace],
    cand_traces: Sequence[PromptTrace],
    *,
    label_base: str | None = None,
    label_cand: str | None = None,
    kl_threshold: float = 0.25,
) -> dict[str, Any]:
    """Compare aligned traces across prompts and categories."""
    base_map = {t.id: t for t in base_traces}
    cand_map = {t.id: t for t in cand_traces}
    shared_ids = [t.id for t in base_traces if t.id in cand_map]

    prompts_out: list[dict[str, Any]] = []
    all_kls: list[float] = []
    all_jss: list[float] = []
    total_flips = 0
    total_tokens = 0
    cat_buckets: dict[str, list[dict[str, Any]]] = defaultdict(list)

    is_synthetic = any(base_map[i].synthetic or cand_map[i].synthetic for i in shared_ids)

    for pid in shared_ids:
        bt = base_map[pid]
        ct = cand_map[pid]
        n = min(len(bt.tokens), len(ct.tokens))
        token_diffs = [compare_token(bt.tokens[i], ct.tokens[i]) for i in range(n)]
        kls = [td["kl"] for td in token_diffs]
        jss = [td["js"] for td in token_diffs]
        flips = sum(1 for td in token_diffs if td["top1_flip"])
        spikes = sum(1 for td in token_diffs if td["kl"] >= kl_threshold)

        all_kls.extend(kls)
        all_jss.extend(jss)
        total_flips += flips
        total_tokens += n

        entry = {
            "id": pid,
            "category": bt.category,
            "prompt": bt.prompt,
            "expected": bt.expected,
            "base_output": bt.output,
            "cand_output": ct.output,
            "base_passed": bt.passed,
            "cand_passed": ct.passed,
            "mean_kl": round(_mean(kls), 6),
            "max_kl": round(max(kls) if kls else 0.0, 6),
            "mean_js": round(_mean(jss), 6),
            "flip_count": flips,
            "flip_rate": round((flips / n) if n else 0.0, 6),
            "kl_spikes": spikes,
            "token_count": n,
            "base_ttft_ms": bt.ttft_ms,
            "cand_ttft_ms": ct.ttft_ms,
            "base_tps": bt.tps,
            "cand_tps": ct.tps,
            "base_vram_mb": bt.vram_mb,
            "cand_vram_mb": ct.vram_mb,
            "tokens": token_diffs,
        }
        prompts_out.append(entry)
        cat_buckets[bt.category].append(entry)

    by_category: list[dict[str, Any]] = []
    for cat in sorted(cat_buckets):
        items = cat_buckets[cat]
        cat_flips = sum(x["flip_count"] for x in items)
        cat_toks = sum(x["token_count"] for x in items)
        base_pass_vals = [x["base_passed"] for x in items if x["base_passed"] is not None]
        cand_pass_vals = [x["cand_passed"] for x in items if x["cand_passed"] is not None]
        by_category.append(
            {
                "category": cat,
                "count": len(items),
                "mean_kl": round(_mean([x["mean_kl"] for x in items]), 6),
                "max_kl": round(max((x["max_kl"] for x in items), default=0.0), 6),
                "flip_rate": round((cat_flips / cat_toks) if cat_toks else 0.0, 6),
                "base_pass_rate": round(_mean([1.0 if v else 0.0 for v in base_pass_vals]), 4) if base_pass_vals else None,
                "cand_pass_rate": round(_mean([1.0 if v else 0.0 for v in cand_pass_vals]), 4) if cand_pass_vals else None,
            }
        )
    by_category.sort(key=lambda c: -c["mean_kl"])

    base_ttft = _mean([base_map[i].ttft_ms for i in shared_ids])
    cand_ttft = _mean([cand_map[i].ttft_ms for i in shared_ids])
    base_tps = _mean([base_map[i].tps for i in shared_ids])
    cand_tps = _mean([cand_map[i].tps for i in shared_ids])
    base_vram = max((base_map[i].vram_mb for i in shared_ids), default=0.0)
    cand_vram = max((cand_map[i].vram_mb for i in shared_ids), default=0.0)

    kl_ci95 = None
    if len(prompts_out) >= 2:
        p_ci = bootstrap_ci([x["mean_kl"] for x in prompts_out], n_resamples=1000, alpha=0.05, seed=42)
        kl_ci95 = [p_ci["ci_low"], p_ci["ci_high"]]

    paired_bp = [x["base_passed"] for x in prompts_out if x["base_passed"] is not None and x["cand_passed"] is not None]
    paired_cp = [x["cand_passed"] for x in prompts_out if x["base_passed"] is not None and x["cand_passed"] is not None]
    acc_stats = paired_accuracy_test(paired_bp, paired_cp, n_resamples=1000, alpha=0.05, seed=42) if paired_bp else None

    first_b = base_map[shared_ids[0]] if shared_ids else None
    first_c = cand_map[shared_ids[0]] if shared_ids else None

    return {
        "labels": {
            "base": label_base or (first_b.precision if first_b else "base"),
            "cand": label_cand or (first_c.precision if first_c else "cand"),
            "model": first_b.model if first_b else "unknown",
        },
        "synthetic": is_synthetic,
        "kl_threshold": kl_threshold,
        "summary": {
            "shared_prompts": len(shared_ids),
            "total_tokens": total_tokens,
            "mean_kl": round(_mean(all_kls), 6),
            "p95_kl": round(_percentile(all_kls, 0.95), 6),
            "max_kl": round(max(all_kls) if all_kls else 0.0, 6),
            "mean_js": round(_mean(all_jss), 6),
            "top1_flips": total_flips,
            "top1_flip_rate": round((total_flips / total_tokens) if total_tokens else 0.0, 6),
            "base_ttft_ms": round(base_ttft, 2),
            "cand_ttft_ms": round(cand_ttft, 2),
            "base_tps": round(base_tps, 2),
            "cand_tps": round(cand_tps, 2),
            "speedup_x": round((cand_tps / base_tps), 2) if base_tps > 0 else None,
            "base_vram_mb": round(base_vram, 1),
            "cand_vram_mb": round(cand_vram, 1),
            "vram_saved_pct": round(((base_vram - cand_vram) / base_vram) * 100.0, 1) if base_vram > 0 else None,
            **({"kl_ci95": kl_ci95} if kl_ci95 is not None else {}),
            **({"acc_stats": acc_stats} if acc_stats is not None else {}),
        },
        "by_category": by_category,
        "prompts": prompts_out,
    }
