"""CI regression gate for quantization quality checks (zero runtime dependencies).

Evaluates a `compare_runs()` report (or loaded JSON/HTML report) against
user-specified thresholds and returns a structured PASS/FAIL verdict suitable
for exit-code gating in GitHub Actions or release pipelines.
"""

from __future__ import annotations

from typing import Any, Mapping

from facet.stats import paired_accuracy_test


def evaluate_gate(
    comp: Mapping[str, Any],
    *,
    max_mean_kl: float | None = None,
    max_p95_kl: float | None = None,
    max_kl: float | None = None,
    max_flip_rate: float | None = None,
    max_axis_kl: Mapping[str, float] | None = None,
    max_acc_drop_pp: float | None = None,
    base_acc: float | None = None,
    cand_acc: float | None = None,
    require_significant: bool = False,
    alpha: float = 0.05,
) -> dict[str, Any]:
    """Evaluate comparison metrics against regression thresholds."""
    summary = comp.get("summary") or {}
    checks: list[dict[str, Any]] = []

    def _add(metric: str, actual: float, threshold: float, unit: str = "") -> None:
        checks.append(
            {
                "metric": metric,
                "actual": round(float(actual), 6),
                "threshold": round(float(threshold), 6),
                "unit": unit,
                "passed": float(actual) <= float(threshold) + 1e-12,
            }
        )

    if max_mean_kl is not None:
        _add("mean_kl", float(summary.get("mean_kl", 0.0)), max_mean_kl, "nats")
    if max_p95_kl is not None:
        _add("p95_kl", float(summary.get("p95_kl", 0.0)), max_p95_kl, "nats")
    if max_kl is not None:
        _add("max_kl", float(summary.get("max_kl", 0.0)), max_kl, "nats")
    if max_flip_rate is not None:
        _add("top1_flip_rate", float(summary.get("top1_flip_rate", 0.0)), max_flip_rate, "ratio")

    if max_axis_kl:
        cat_map = {c["category"]: float(c.get("mean_kl", 0.0)) for c in (comp.get("by_category") or [])}
        for axis, limit in max_axis_kl.items():
            if axis not in cat_map:
                checks.append(
                    {
                        "metric": f"axis_kl:{axis}",
                        "actual": 0.0,
                        "threshold": round(float(limit), 6),
                        "unit": "missing",
                        "passed": False,
                    }
                )
            else:
                _add(f"axis_kl:{axis}", cat_map[axis], limit, "nats")

    if max_acc_drop_pp is not None:
        paired_bp = [
            bool(p["base_passed"])
            for p in (comp.get("prompts") or [])
            if p.get("base_passed") is not None and p.get("cand_passed") is not None
        ]
        paired_cp = [
            bool(p["cand_passed"])
            for p in (comp.get("prompts") or [])
            if p.get("base_passed") is not None and p.get("cand_passed") is not None
        ]
        acc_stats = (
            paired_accuracy_test(paired_bp, paired_cp, alpha=alpha)
            if paired_bp
            else (summary.get("acc_stats") if isinstance(summary.get("acc_stats"), Mapping) else None)
        )
        eff_base = base_acc if base_acc is not None else (float(acc_stats["base_acc"]) if acc_stats else None)
        eff_cand = cand_acc if cand_acc is not None else (float(acc_stats["cand_acc"]) if acc_stats else None)
        if eff_base is None or eff_cand is None:
            checks.append(
                {
                    "metric": "acc_drop_pp",
                    "actual": 0.0,
                    "threshold": round(float(max_acc_drop_pp), 6),
                    "unit": "missing",
                    "passed": False,
                }
            )
        else:
            drop_pp = (float(eff_base) - float(eff_cand)) * 100.0
            p_val = float(acc_stats["p_value"]) if acc_stats and "p_value" in acc_stats else None
            exceeded = drop_pp > float(max_acc_drop_pp) + 1e-12
            if require_significant and p_val is not None:
                is_pass = not (exceeded and p_val < alpha)
            else:
                is_pass = not exceeded
            checks.append(
                {
                    "metric": "acc_drop_pp",
                    "actual": round(drop_pp, 6),
                    "threshold": round(float(max_acc_drop_pp), 6),
                    "unit": "pp",
                    "passed": is_pass,
                    **({"p_value": round(p_val, 6), "require_significant": require_significant, "alpha": alpha} if p_val is not None else {}),
                }
            )

    failed = sum(1 for c in checks if not c["passed"])
    return {
        "passed": failed == 0,
        "failed_count": failed,
        "total_checks": len(checks),
        "checks": checks,
        "labels": dict(comp.get("labels") or {}),
    }


def render_gate_md(result: Mapping[str, Any], *, title: str = "facet CI Regression Gate") -> str:
    """Render a concise Markdown CI gate report."""
    status = "✅ PASS" if result.get("passed") else "❌ FAIL"
    labels = result.get("labels") or {}
    model = labels.get("model", "unknown")
    base = labels.get("base", "base")
    cand = labels.get("cand", "cand")
    lines = [
        f"# {title}",
        "",
        f"- **Verdict:** **{status}** ({result['total_checks'] - result['failed_count']}/{result['total_checks']} checks passed)",
        f"- **Comparison:** `{base}` → `{cand}` (`{model}`)",
        "",
        "| Metric | Actual | Limit | Status |",
        "| --- | ---: | ---: | :---: |",
    ]
    for c in result.get("checks") or []:
        if c.get("unit") == "missing":
            actual_s = "missing"
            limit_s = f"<= {c['threshold']:.4f}"
        elif c.get("unit") == "ratio":
            actual_s = f"{c['actual']*100:.2f}% ({c['actual']:.4f})"
            limit_s = f"<= {c['threshold']*100:.2f}% ({c['threshold']:.4f})"
        elif c.get("unit") == "pp":
            actual_s = f"{c['actual']:+.2f} pp"
            if c.get("p_value") is not None:
                actual_s += f" (p={c['p_value']:.4f})"
            limit_s = f"<= {c['threshold']:.2f} pp"
            if c.get("require_significant"):
                limit_s += f" & p<{c.get('alpha', 0.05):.2f}"
        else:
            actual_s = f"{c['actual']:.4f}"
            limit_s = f"<= {c['threshold']:.4f}"
        badge = "✅ PASS" if c["passed"] else "❌ FAIL"
        lines.append(f"| `{c['metric']}` | {actual_s} | {limit_s} | {badge} |")
    return "\n".join(lines) + "\n"
