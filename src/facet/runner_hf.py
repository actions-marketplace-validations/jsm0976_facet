"""Optional GPU runner for HuggingFace models (designed for RTX 4070 SUPER 12GB / Colab T4).

All heavy dependencies (`torch`, `transformers`, `bitsandbytes`) are imported lazily
so core `facet` analysis, comparison, and HTML X-ray commands remain zero-dependency.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Literal

from facet.schemas import PromptTrace, TokenStep, save_traces

PrecisionMode = Literal["fp16", "bf16", "int8", "nf4"]


def _load_prompts(path: str | Path) -> list[dict]:
    text = Path(path).read_text(encoding="utf-8").strip()
    if not text:
        return []
    if text.startswith("["):
        return json.loads(text)
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def run_hf_trace(
    model_id: str,
    prompts_path: str | Path,
    out_path: str | Path,
    *,
    precision: PrecisionMode = "fp16",
    max_new_tokens: int = 96,
    top_k: int = 5,
    teacher_forcing_from: str | Path | None = None,
) -> list[PromptTrace]:
    """Run greedy decoding (or teacher-forced scoring) and dump token-level top-k logprobs.

    When ``teacher_forcing_from`` points to a baseline FP16 trace JSONL, the quantized model
    evaluates exact probability distributions at every baseline token position — guaranteeing
    1:1 aligned token-by-token KL/JS divergence without sequence drift.
    """
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    except ImportError as exc:
        raise RuntimeError(
            "GPU dependencies are not installed. Install with: pip install -e '.[gpu]'"
        ) from exc

    prompts = _load_prompts(prompts_path)
    teacher_map: dict[str, list[str]] = {}
    if teacher_forcing_from:
        for row in _load_prompts(teacher_forcing_from):
            teacher_map[str(row["id"])] = [str(t["token"]) for t in row.get("tokens", [])]

    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=False)
    kwargs: dict = {"device_map": "auto"}
    if precision == "fp16":
        kwargs["torch_dtype"] = torch.float16
    elif precision == "bf16":
        kwargs["torch_dtype"] = torch.bfloat16
    elif precision == "int8":
        kwargs["quantization_config"] = BitsAndBytesConfig(load_in_8bit=True)
    elif precision == "nf4":
        kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
        )
    else:
        raise ValueError(f"Unsupported precision mode: {precision}")

    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()

    model = AutoModelForCausalLM.from_pretrained(model_id, **kwargs)
    model.eval()
    device = next(model.parameters()).device

    traces: list[PromptTrace] = []
    for item in prompts:
        pid = str(item["id"])
        prompt_text = str(item["prompt"])
        enc = tokenizer(prompt_text, return_tensors="pt").to(device)
        prompt_len = int(enc["input_ids"].shape[1])

        steps: list[TokenStep] = []
        ttft_ms = 0.0
        gen_tokens: list[int] = []

        t_start = time.perf_counter()
        with torch.no_grad():
            if pid in teacher_map and teacher_map[pid]:
                # Exact aligned scoring at baseline token positions.
                target_ids = tokenizer.convert_tokens_to_ids(teacher_map[pid])
                # Fallback to encoding concatenated output if raw pieces aren't in vocab.
                full_ids = enc["input_ids"]
                if any(tid is None or tid == tokenizer.unk_token_id for tid in target_ids):
                    target_text = "".join(teacher_map[pid])
                    target_ids = tokenizer(target_text, add_special_tokens=False)["input_ids"]
                target_tensor = torch.tensor([target_ids], device=device, dtype=torch.long)
                combined = torch.cat([full_ids, target_tensor], dim=1)
                out = model(input_ids=combined)
                ttft_ms = (time.perf_counter() - t_start) * 1000.0
                logits = out.logits[0, prompt_len - 1 : prompt_len - 1 + len(target_ids)]
                probs_all = torch.softmax(logits.float(), dim=-1)
                for pos, tid in enumerate(target_ids):
                    probs = probs_all[pos]
                    top_vals, top_idxs = torch.topk(probs, k=min(top_k, probs.shape[-1]))
                    tok_text = tokenizer.decode([int(tid)])
                    steps.append(
                        TokenStep(
                            pos=pos,
                            token=tok_text,
                            prob=float(probs[int(tid)].item()),
                            top_k=[
                                {"token": tokenizer.decode([int(ix)]), "prob": float(val)}
                                for val, ix in zip(top_vals.tolist(), top_idxs.tolist())
                            ],
                        )
                    )
                gen_tokens = target_ids
            else:
                past = None
                next_input = enc["input_ids"]
                for pos in range(max_new_tokens):
                    out = model(input_ids=next_input, past_key_values=past, use_cache=True)
                    past = out.past_key_values
                    probs = torch.softmax(out.logits[0, -1].float(), dim=-1)
                    if pos == 0:
                        ttft_ms = (time.perf_counter() - t_start) * 1000.0
                    top_vals, top_idxs = torch.topk(probs, k=min(top_k, probs.shape[-1]))
                    chosen = int(top_idxs[0].item())
                    gen_tokens.append(chosen)
                    steps.append(
                        TokenStep(
                            pos=pos,
                            token=tokenizer.decode([chosen]),
                            prob=float(top_vals[0].item()),
                            top_k=[
                                {"token": tokenizer.decode([int(ix)]), "prob": float(val)}
                                for val, ix in zip(top_vals.tolist(), top_idxs.tolist())
                            ],
                        )
                    )
                    if tokenizer.eos_token_id is not None and chosen == tokenizer.eos_token_id:
                        break
                    next_input = torch.tensor([[chosen]], device=device, dtype=torch.long)

        elapsed = max(1e-6, time.perf_counter() - t_start)
        tps = len(gen_tokens) / elapsed
        vram_mb = (torch.cuda.max_memory_allocated() / (1024 * 1024)) if torch.cuda.is_available() else 0.0
        output_text = tokenizer.decode(gen_tokens, skip_special_tokens=True)

        traces.append(
            PromptTrace(
                id=pid,
                category=str(item.get("category", "uncategorized")),
                model=model_id,
                precision=precision,
                prompt=prompt_text,
                output=output_text,
                ttft_ms=round(ttft_ms, 2),
                tps=round(tps, 2),
                vram_mb=round(vram_mb, 1),
                synthetic=False,
                expected=str(item.get("expected", "")),
                tokens=steps,
                meta={"teacher_forced": bool(pid in teacher_map)},
            )
        )

    save_traces(traces, out_path)
    return traces
