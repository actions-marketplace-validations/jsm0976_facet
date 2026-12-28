"""CI regression gate for quantization quality checks (zero runtime dependencies).

Evaluates a `compare_runs()` report (or loaded JSON/HTML report) against
user-specified thresholds and returns a structured PASS/FAIL verdict suitable
for exit-code gating in GitHub Actions or release pipelines.
"""

from __future__ import annotations

from typing import Any, Mapping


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
        if base_acc is None or cand_acc is None:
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
            drop_pp = (float(base_acc) - float(cand_acc)) * 100.0
            _add("acc_drop_pp", drop_pp, max_acc_drop_pp, "pp")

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
            limit_s = f"<= {c['threshold']:.2f} pp"
        else:
            actual_s = f"{c['actual']:.4f}"
            limit_s = f"<= {c['threshold']:.4f}"
        badge = "✅ PASS" if c["passed"] else "❌ FAIL"
        lines.append(f"| `{c['metric']}` | {actual_s} | {limit_s} | {badge} |")
    return "\n".join(lines) + "\n"
