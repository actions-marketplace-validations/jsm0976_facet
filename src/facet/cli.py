"""Command-line interface for facet."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from facet.divergence import compare_runs
from facet.runner_hf import run_hf_trace
from facet.schemas import load_traces
from facet.xray import render_xray_html


def _write_or_print(content: str, out_path: str | None) -> None:
    if out_path:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        print(f"wrote {dest}")
    else:
        sys.stdout.write(content)


def _render_compare_md(comp: dict) -> str:
    s = comp["summary"]
    lb = comp["labels"]
    lines = [
        f"# facet compare: `{lb['base']}` → `{lb['cand']}` ({lb['model']})",
        "",
    ]
    if comp.get("synthetic"):
        lines += ["> **Note:** Preview synthetic trace (`synthetic=true`). Replace with RTX GPU runs for real results.", ""]
    lines += [
        f"- **Shared prompts:** {s['shared_prompts']} · **Aligned tokens:** {s['total_tokens']}",
        f"- **Mean / p95 / Max KL:** `{s['mean_kl']:.4f}` / `{s['p95_kl']:.4f}` / `{s['max_kl']:.4f}` nats",
        f"- **Top-1 Flip Rate:** `{s['top1_flip_rate'] * 100:.2f}%` (`{s['top1_flips']}/{s['total_tokens']}`)",
        f"- **Throughput:** `{s['base_tps']}` → `{s['cand_tps']}` tok/s (`{s['speedup_x']}x`) · **VRAM:** `{s['base_vram_mb']}` → `{s['cand_vram_mb']}` MB (`-{s['vram_saved_pct']}%`)",
        "",
        "## Breakdown by Category",
        "",
        "| Category | n | Mean KL | Max KL | Top-1 Flip Rate |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for c in comp["by_category"]:
        lines.append(
            f"| {c['category']} | {c['count']} | {c['mean_kl']:.4f} | {c['max_kl']:.4f} | {c['flip_rate'] * 100:.2f}% |"
        )
    return "\n".join(lines) + "\n"


def _cmd_compare(args: argparse.Namespace) -> int:
    comp = compare_runs(
        load_traces(args.baseline),
        load_traces(args.candidate),
        label_base=args.label_a,
        label_cand=args.label_b,
        kl_threshold=args.kl_threshold,
    )
    if args.format == "json":
        _write_or_print(json.dumps(comp, ensure_ascii=False, indent=2) + "\n", args.out)
    else:
        _write_or_print(_render_compare_md(comp), args.out)
    return 0


def _cmd_xray(args: argparse.Namespace) -> int:
    comp = compare_runs(
        load_traces(args.baseline),
        load_traces(args.candidate),
        label_base=args.label_a,
        label_cand=args.label_b,
        kl_threshold=args.kl_threshold,
    )
    _write_or_print(render_xray_html(comp, title=args.title), args.out)
    return 0


def _cmd_run_hf(args: argparse.Namespace) -> int:
    traces = run_hf_trace(
        args.model,
        args.prompts,
        args.out,
        precision=args.precision,
        max_new_tokens=args.max_new_tokens,
        top_k=args.top_k,
        teacher_forcing_from=args.teacher_forcing_from,
    )
    print(f"saved {len(traces)} traces to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="facet",
        description="Korean LLM quantization collapse analyzer & interactive token-probability X-ray.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_cmp = sub.add_parser("compare", help="Compare baseline and quantized trace JSONL files.")
    p_cmp.add_argument("baseline")
    p_cmp.add_argument("candidate")
    p_cmp.add_argument("--label-a")
    p_cmp.add_argument("--label-b")
    p_cmp.add_argument("--kl-threshold", type=float, default=0.25)
    p_cmp.add_argument("--format", choices=["md", "json"], default="md")
    p_cmp.add_argument("--out")
    p_cmp.set_defaults(func=_cmd_compare)

    p_xr = sub.add_parser("xray", help="Render standalone interactive HTML token-probability X-ray.")
    p_xr.add_argument("baseline")
    p_xr.add_argument("candidate")
    p_xr.add_argument("--label-a")
    p_xr.add_argument("--label-b")
    p_xr.add_argument("--kl-threshold", type=float, default=0.25)
    p_xr.add_argument("--title")
    p_xr.add_argument("--out", required=True)
    p_xr.set_defaults(func=_cmd_xray)

    p_run = sub.add_parser("run-hf", help="Run HuggingFace model locally (requires `pip install -e .[gpu]`).")
    p_run.add_argument("--model", required=True, help="e.g. Qwen/Qwen2.5-3B-Instruct or LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct")
    p_run.add_argument("--prompts", required=True, help="Path to diagnostic prompt JSONL.")
    p_run.add_argument("--precision", choices=["fp16", "bf16", "int8", "nf4"], default="fp16")
    p_run.add_argument("--teacher-forcing-from", help="Align token positions to a baseline FP16 trace JSONL.")
    p_run.add_argument("--max-new-tokens", type=int, default=96)
    p_run.add_argument("--top-k", type=int, default=5)
    p_run.add_argument("--out", required=True)
    p_run.set_defaults(func=_cmd_run_hf)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
