"""Zero-dependency statistical significance utilities for facet (bootstrap CI & exact McNemar)."""

from __future__ import annotations

import math
import random
from typing import Sequence


def bootstrap_ci(
    values: Sequence[float],
    *,
    n_resamples: int = 2000,
    alpha: float = 0.05,
    seed: int = 42,
) -> dict:
    """Compute a deterministic percentile bootstrap confidence interval for the mean."""
    xs = [float(v) for v in values]
    n = len(xs)
    if n == 0:
        return {"mean": 0.0, "ci_low": 0.0, "ci_high": 0.0, "std_err": 0.0, "n": 0, "alpha": alpha}
    mean = sum(xs) / n
    if n == 1 or n_resamples <= 0:
        return {
            "mean": round(mean, 6),
            "ci_low": round(mean, 6),
            "ci_high": round(mean, 6),
            "std_err": 0.0,
            "n": n,
            "alpha": alpha,
        }
    rng = random.Random(seed)
    means: list[float] = []
    for _ in range(n_resamples):
        s = 0.0
        for _ in range(n):
            s += xs[rng.randrange(n)]
        means.append(s / n)
    means.sort()
    lo_idx = max(0, min(n_resamples - 1, int(math.floor((alpha / 2.0) * n_resamples))))
    hi_idx = max(0, min(n_resamples - 1, int(math.ceil((1.0 - alpha / 2.0) * n_resamples)) - 1))
    m_avg = sum(means) / n_resamples
    var = sum((m - m_avg) ** 2 for m in means) / max(1, n_resamples - 1)
    return {
        "mean": round(mean, 6),
        "ci_low": round(means[lo_idx], 6),
        "ci_high": round(means[hi_idx], 6),
        "std_err": round(math.sqrt(var), 6),
        "n": n,
        "alpha": alpha,
    }


def paired_bootstrap_test(
    values_a: Sequence[float],
    values_b: Sequence[float],
    *,
    n_resamples: int = 2000,
    alpha: float = 0.05,
    seed: int = 42,
) -> dict:
    """Paired bootstrap CI on (b - a) plus two-sided paired sign-flip permutation p-value."""
    n = min(len(values_a), len(values_b))
    if n == 0:
        return {
            "mean_diff": 0.0,
            "ci_low": 0.0,
            "ci_high": 0.0,
            "p_value": 1.0,
            "significant": False,
            "n": 0,
            "alpha": alpha,
        }
    diffs = [float(values_b[i]) - float(values_a[i]) for i in range(n)]
    ci = bootstrap_ci(diffs, n_resamples=n_resamples, alpha=alpha, seed=seed)
    obs = abs(sum(diffs) / n)
    if obs == 0.0 or n_resamples <= 0:
        p_val = 1.0 if obs == 0.0 else 0.0
    else:
        rng = random.Random(seed + 1)
        extreme = 0
        for _ in range(n_resamples):
            s = 0.0
            for d in diffs:
                s += d if rng.random() < 0.5 else -d
            if abs(s / n) >= obs - 1e-12:
                extreme += 1
        p_val = (extreme + 1.0) / (n_resamples + 1.0)
    return {
        "mean_diff": ci["mean"],
        "ci_low": ci["ci_low"],
        "ci_high": ci["ci_high"],
        "p_value": round(min(1.0, p_val), 6),
        "significant": bool(p_val < alpha),
        "n": n,
        "alpha": alpha,
    }


def mcnemar_exact(
    both_pass: int,
    base_only: int,
    cand_only: int,
    both_fail: int,
    *,
    alpha: float = 0.05,
) -> dict:
    """Exact two-sided binomial McNemar test on paired binary outcomes."""
    b = max(0, int(base_only))
    c = max(0, int(cand_only))
    n = b + c
    if n == 0:
        p_val = 1.0
    else:
        m = min(b, c)
        tail = sum(math.comb(n, k) for k in range(m + 1))
        # Use ldexp to avoid float overflow for large n
        p_val = min(1.0, math.ldexp(2.0 * float(tail), -n) if n < 1020 else 2.0 * float(tail) / float(1 << n))
    return {
        "both_pass": int(both_pass),
        "base_only": b,
        "cand_only": c,
        "both_fail": int(both_fail),
        "n_discordant": n,
        "p_value": round(p_val, 8),
        "significant": bool(p_val < alpha),
        "alpha": alpha,
    }


def paired_accuracy_test(
    base_passed: Sequence[bool],
    cand_passed: Sequence[bool],
    *,
    n_resamples: int = 2000,
    alpha: float = 0.05,
    seed: int = 42,
) -> dict:
    """Paired accuracy drop (percentage points) with bootstrap CI and exact McNemar p-value."""
    n = min(len(base_passed), len(cand_passed))
    if n == 0:
        return {
            "n": 0,
            "base_acc": 0.0,
            "cand_acc": 0.0,
            "acc_drop_pp": 0.0,
            "ci_low_pp": 0.0,
            "ci_high_pp": 0.0,
            "p_value": 1.0,
            "significant": False,
            "alpha": alpha,
            "mcnemar": mcnemar_exact(0, 0, 0, 0, alpha=alpha),
        }
    bp = [bool(base_passed[i]) for i in range(n)]
    cp = [bool(cand_passed[i]) for i in range(n)]
    both_pass = sum(1 for a, b in zip(bp, cp) if a and b)
    base_only = sum(1 for a, b in zip(bp, cp) if a and not b)
    cand_only = sum(1 for a, b in zip(bp, cp) if not a and b)
    both_fail = sum(1 for a, b in zip(bp, cp) if not a and not b)
    drop_vals = [((1.0 if a else 0.0) - (1.0 if b else 0.0)) * 100.0 for a, b in zip(bp, cp)]
    ci = bootstrap_ci(drop_vals, n_resamples=n_resamples, alpha=alpha, seed=seed)
    mc = mcnemar_exact(both_pass, base_only, cand_only, both_fail, alpha=alpha)
    base_acc = sum(1 for a in bp if a) / n
    cand_acc = sum(1 for b in cp if b) / n
    return {
        "n": n,
        "base_acc": round(base_acc, 4),
        "cand_acc": round(cand_acc, 4),
        "acc_drop_pp": round((base_acc - cand_acc) * 100.0, 2),
        "ci_low_pp": round(ci["ci_low"], 2),
        "ci_high_pp": round(ci["ci_high"], 2),
        "p_value": mc["p_value"],
        "significant": mc["significant"],
        "alpha": alpha,
        "mcnemar": mc,
    }
