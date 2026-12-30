"""Reasoning / Chain-of-Thought (`<think>...</think>`) token divergence analyzer.

Pure Python standard library — zero runtime dependencies.
Separates KL divergence and top-1 flips inside `<think>` reasoning traces from
final answer tokens, flagging truncated/unclosed `<think>` loops caused by
quantization.
"""

from __future__ import annotations

import math
from collections import defaultdict
from typing import Any, Mapping, Sequence


def _mean(vals: Sequence[float]) -> float:
    return sum(vals) / len(vals) if vals else 0.0


def _p95(vals: Sequence[float]) -> float:
    if not vals:
        return 0.0
    ordered = sorted(vals)
    idx = min(len(ordered) - 1, max(0, math.floor(len(ordered) * 0.95)))
    return float(ordered[idx])


def _text_has_unclosed_tag(text: str, open_tag: str = "<think>", close_tag: str = "</think>") -> bool:
    low = (text or "").lower()
    op = open_tag.lower()
    cl = close_tag.lower()
    return op in low and low.rfind(op) > low.rfind(cl)


def split_reasoning_tokens(
    tokens: Sequence[Mapping[str, Any]],
    *,
    open_tag: str = "<think>",
    close_tag: str = "</think>",
    token_key: str = "base_token",
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], bool]:
    """Split aligned token diff dicts into `(think_tokens, answer_tokens, closed_think)`.

    Handles both single special tokens (`<think>`, `</think>`) and split sub-tokens
    (`<`, `think`, `>`) by tracking a cumulative decoded text buffer.
    """
    op = open_tag.lower()
    cl = close_tag.lower()
    think: list[dict[str, Any]] = []
    answer: list[dict[str, Any]] = []
    buf = ""
    state = "before"  # before | inside | after
    seen_think = False
    closed = False

    for td in tokens:
        d = dict(td)
        piece = str(d.get(token_key, d.get("token", "")))
        buf += piece
        low_buf = buf.lower()

        if state == "before":
            if op in low_buf:
                seen_think = True
                if cl in low_buf[low_buf.find(op) + len(op) :]:
                    state = "after"
                    closed = True
                    think.append(d)
                else:
                    state = "inside"
                    think.append(d)
            else:
                answer.append(d)
        elif state == "inside":
            think.append(d)
            after_open = low_buf[low_buf.rfind(op) + len(op) :]
            if cl in after_open:
                state = "after"
                closed = True
        else:
            answer.append(d)

    if not seen_think:
        return [], [dict(td) for td in tokens], True
    return think, answer, closed


def analyze_reasoning(
    comp: Mapping[str, Any],
    *,
    open_tag: str = "<think>",
    close_tag: str = "</think>",
) -> dict[str, Any]:
    """Compare token divergence inside `<think>` vs final answer tokens."""
    labels = dict(comp.get("labels") or {})
    prompts = comp.get("prompts") or []

    all_think_kls: list[float] = []
    all_ans_kls: list[float] = []
    think_flips = 0
    ans_flips = 0
    prompts_with_think = 0
    base_unclosed = 0
    cand_unclosed = 0
    first_flip_ratios: list[float] = []

    cat_data: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"t_kls": [], "a_kls": [], "t_flips": 0, "a_flips": 0, "n": 0}
    )
    per_prompt: list[dict[str, Any]] = []

    for p in prompts:
        cat = str(p.get("category", "uncategorized"))
        toks = p.get("tokens") or []
        t_toks, a_toks, closed = split_reasoning_tokens(toks, open_tag=open_tag, close_tag=close_tag)

        b_out = str(p.get("base_output", ""))
        c_out = str(p.get("cand_output", ""))
        b_unc = _text_has_unclosed_tag(b_out, open_tag, close_tag) or (bool(t_toks) and not closed)
        c_unc = _text_has_unclosed_tag(c_out, open_tag, close_tag)
        if b_unc:
            base_unclosed += 1
        if c_unc:
            cand_unclosed += 1

        t_kls = [float(x.get("kl", 0.0)) for x in t_toks]
        a_kls = [float(x.get("kl", 0.0)) for x in a_toks]
        tf = sum(1 for x in t_toks if x.get("top1_flip"))
        af = sum(1 for x in a_toks if x.get("top1_flip"))

        all_think_kls.extend(t_kls)
        all_ans_kls.extend(a_kls)
        think_flips += tf
        ans_flips += af

        cat_entry = cat_data[cat]
        cat_entry["t_kls"].extend(t_kls)
        cat_entry["a_kls"].extend(a_kls)
        cat_entry["t_flips"] += tf
        cat_entry["a_flips"] += af
        cat_entry["n"] += 1

        first_ratio = None
        if t_toks:
            prompts_with_think += 1
            for i, x in enumerate(t_toks):
                if x.get("top1_flip"):
                    first_ratio = i / len(t_toks)
                    first_flip_ratios.append(first_ratio)
                    break

        per_prompt.append(
            {
                "id": str(p.get("id", "")),
                "category": cat,
                "has_think": bool(t_toks),
                "closed_think": closed,
                "cand_unclosed": c_unc,
                "think_tokens": len(t_toks),
                "answer_tokens": len(a_toks),
                "think_mean_kl": round(_mean(t_kls), 6),
                "answer_mean_kl": round(_mean(a_kls), 6),
                "think_flips": tf,
                "answer_flips": af,
                "first_think_flip_ratio": round(first_ratio, 4) if first_ratio is not None else None,
            }
        )

    t_count = len(all_think_kls)
    a_count = len(all_ans_kls)
    total_toks = t_count + a_count
    t_mean = _mean(all_think_kls)
    a_mean = _mean(all_ans_kls)
    kl_ratio = (t_mean / a_mean) if a_mean > 1e-9 else None

    by_category: list[dict[str, Any]] = []
    for cat in sorted(cat_data):
        d = cat_data[cat]
        tc = len(d["t_kls"])
        ac = len(d["a_kls"])
        by_category.append(
            {
                "category": cat,
                "count": d["n"],
                "think_tokens": tc,
                "answer_tokens": ac,
                "think_mean_kl": round(_mean(d["t_kls"]), 6),
                "answer_mean_kl": round(_mean(d["a_kls"]), 6),
                "think_flip_rate": round(d["t_flips"] / tc, 6) if tc else 0.0,
                "answer_flip_rate": round(d["a_flips"] / ac, 6) if ac else 0.0,
            }
        )

    return {
        "labels": labels,
        "open_tag": open_tag,
        "close_tag": close_tag,
        "total_prompts": len(prompts),
        "prompts_with_think": prompts_with_think,
        "base_unclosed_think": base_unclosed,
        "cand_unclosed_think": cand_unclosed,
        "think_tokens": t_count,
        "answer_tokens": a_count,
        "think_token_share": round(t_count / total_toks, 4) if total_toks else 0.0,
        "think_mean_kl": round(t_mean, 6),
        "answer_mean_kl": round(a_mean, 6),
        "think_p95_kl": round(_p95(all_think_kls), 6),
        "answer_p95_kl": round(_p95(all_ans_kls), 6),
        "kl_ratio_think_to_answer": round(kl_ratio, 3) if kl_ratio is not None else None,
        "think_flips": think_flips,
        "answer_flips": ans_flips,
        "think_flip_rate": round(think_flips / t_count, 6) if t_count else 0.0,
        "answer_flip_rate": round(ans_flips / a_count, 6) if a_count else 0.0,
        "mean_first_think_flip_ratio": round(_mean(first_flip_ratios), 4) if first_flip_ratios else None,
        "by_category": by_category,
        "per_prompt": per_prompt,
    }


def render_reasoning_md(report: Mapping[str, Any], *, title: str = "facet Reasoning <think> Analysis") -> str:
    """Render a `analyze_reasoning()` dict into concise Markdown."""
    lb = report.get("labels") or {}
    lines = [
        f"# {title}",
        "",
        f"- **Model:** `{lb.get('model', 'unknown')}` (`{lb.get('base', 'base')}` → `{lb.get('cand', 'cand')}`)",
        f"- **Prompts w/ `{report['open_tag']}`:** {report['prompts_with_think']}/{report['total_prompts']} · **Think Token Share:** `{report['think_token_share']*100:.1f}%`",
        f"- **Unclosed `{report['open_tag']}` (base / cand):** `{report['base_unclosed_think']}` / `{report['cand_unclosed_think']}`",
    ]
    if report.get("kl_ratio_think_to_answer") is not None:
        lines.append(f"- **KL Ratio (Think / Answer):** `{report['kl_ratio_think_to_answer']:.2f}x`")
    if report.get("mean_first_think_flip_ratio") is not None:
        lines.append(f"- **Mean First Flip Position inside Think:** `{report['mean_first_think_flip_ratio']*100:.1f}%` into `<think>`")
    lines += [
        "",
        "| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |",
        "| --- | ---: | ---: | ---: | ---: |",
        f"| `{report['open_tag']}` (reasoning) | {report['think_tokens']} | {report['think_mean_kl']:.4f} | {report['think_p95_kl']:.4f} | {report['think_flip_rate']*100:.2f}% ({report['think_flips']}) |",
        f"| Final answer | {report['answer_tokens']} | {report['answer_mean_kl']:.4f} | {report['answer_p95_kl']:.4f} | {report['answer_flip_rate']*100:.2f}% ({report['answer_flips']}) |",
    ]
    if report.get("by_category"):
        lines += [
            "",
            "## Breakdown by Category",
            "",
            "| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for c in report["by_category"]:
            lines.append(
                f"| `{c['category']}` | {c['think_tokens']} | {c['answer_tokens']} | "
                f"{c['think_mean_kl']:.4f} | {c['answer_mean_kl']:.4f} | "
                f"{c['think_flip_rate']*100:.2f}% | {c['answer_flip_rate']*100:.2f}% |"
            )
    return "\n".join(lines) + "\n"
