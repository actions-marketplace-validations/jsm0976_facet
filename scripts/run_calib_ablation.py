#!/usr/bin/env python3
"""Korean vs. English calibration ablation helper for GPTQ/AWQ 4-bit quantization.

Supports `--dry-run` on CPU machines to inspect exact calibration sample counts,
token budgets, and output paths before running on RTX 4070 SUPER 12GB.

Install optional backend on desktop:
    pip install autoawq          # for --method awq
    pip install gptqmodel        # for --method gptq
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_texts(path: Path) -> list[str]:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [str(r["text"]) for r in rows]


def main() -> int:
    ap = argparse.ArgumentParser(description="Quantize a HF model using Korean or English calibration passages.")
    ap.add_argument("--model", required=True, help="e.g. Qwen/Qwen2.5-3B-Instruct")
    ap.add_argument("--calib", required=True, help="Path to calib_ko_128.jsonl or calib_en_128.jsonl")
    ap.add_argument("--method", choices=["gptq", "awq"], default="awq")
    ap.add_argument("--bits", type=int, default=4)
    ap.add_argument("--group-size", type=int, default=128)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    calib_path = Path(args.calib)
    texts = load_texts(calib_path)
    out_dir = Path(args.out_dir)

    summary = {
        "model": args.model,
        "method": args.method,
        "bits": args.bits,
        "group_size": args.group_size,
        "calib_file": str(calib_path),
        "samples": len(texts),
        "avg_chars": round(sum(len(t) for t in texts) / max(1, len(texts)), 1),
        "out_dir": str(out_dir),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if args.dry_run:
        print("DRY RUN OK — no GPU quantization executed.")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)

    if args.method == "awq":
        try:
            from awq import AutoAWQForCausalLM
            from transformers import AutoTokenizer
        except ImportError as exc:
            raise RuntimeError("Install AutoAWQ first: pip install autoawq") from exc

        tokenizer = AutoTokenizer.from_pretrained(args.model, trust_remote_code=False)
        model = AutoAWQForCausalLM.from_pretrained(args.model, trust_remote_code=False)
        quant_config = {"zero_point": True, "q_group_size": args.group_size, "w_bit": args.bits, "version": "GEMM"}
        model.quantize(tokenizer, quant_config=quant_config, calib_data=texts)
        model.save_quantized(str(out_dir))
        tokenizer.save_pretrained(str(out_dir))
        print(f"saved AWQ quantized model -> {out_dir}")
        return 0

    try:
        from gptqmodel import GPTQModel, QuantizeConfig
    except ImportError as exc:
        raise RuntimeError("Install GPTQModel first: pip install gptqmodel") from exc

    qcfg = QuantizeConfig(bits=args.bits, group_size=args.group_size)
    model = GPTQModel.load(args.model, qcfg)
    model.quantize(texts)
    model.save(str(out_dir))
    print(f"saved GPTQ quantized model -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
