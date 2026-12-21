# facet

> **Korean LLM quantization collapse analyzer & interactive token-probability X-ray.**

Average benchmark scores hide where quantized models actually break. `facet` compares a full-precision baseline (`FP16`/`BF16`) against quantized runs (`INT8`/`NF4`/`AWQ`/`GGUF`) at the **token probability level** — pinpointing exactly which Korean diagnostic axis (arithmetic, citation, grammar particles, JSON schema, refusal, long-context) flips first — and renders a standalone interactive **X-ray HTML viewer**.

- **Zero runtime dependencies** for analysis, divergence math (`KL` / `JS` / entropy / top-1 flips), and HTML X-ray rendering.
- **Teacher-forced aligned scoring** (`--teacher-forcing-from`) keeps exact 1:1 token alignment between `FP16` and quantized runs so divergence metrics don't drift.
- **Designed for consumer GPUs** (e.g., `RTX 4070 SUPER 12GB` / `Colab T4 16GB`).

---

## Install

```bash
git clone https://github.com/jsm0976/facet.git
cd facet

# Core analyzer + X-ray viewer (pure Python stdlib >= 3.11)
pip install -e .

# Optional GPU runner (for RTX 4070 SUPER / CUDA)
pip install -e ".[gpu]"
```

---

## Quickstart (preview with included synthetic trace)

```bash
# Compare aligned FP16 vs INT4 traces
facet compare examples/sample_fp16.jsonl examples/sample_int4.jsonl

# Render standalone interactive X-ray viewer
facet xray examples/sample_fp16.jsonl examples/sample_int4.jsonl --out out/xray.html
```

*(Note: `examples/sample_*.jsonl` are small **synthetic** preview traces labeled `"synthetic": true` so you can inspect the interface before running real GPU models.)*

---

## Running real experiments on RTX 4070 SUPER (12GB)

```bash
# 1. Baseline FP16 trace (e.g., EXAONE-3.5-2.4B or Qwen2.5-3B)
facet run-hf \
  --model Qwen/Qwen2.5-3B-Instruct \
  --prompts examples/ko_diagnostic_seed.jsonl \
  --precision fp16 \
  --out runs/qwen3b_fp16.jsonl

# 2. Teacher-forced INT4 (NF4) aligned scoring at exact baseline token positions
facet run-hf \
  --model Qwen/Qwen2.5-3B-Instruct \
  --prompts examples/ko_diagnostic_seed.jsonl \
  --precision nf4 \
  --teacher-forcing-from runs/qwen3b_fp16.jsonl \
  --out runs/qwen3b_nf4.jsonl

# 3. Generate collapse report & interactive X-ray HTML
facet compare runs/qwen3b_fp16.jsonl runs/qwen3b_nf4.jsonl --out runs/report.md
facet xray runs/qwen3b_fp16.jsonl runs/qwen3b_nf4.jsonl --out runs/xray.html
```

---

## Planned 6-Axis Korean Diagnostic Suite

| Axis | Failure mode targeted |
| --- | --- |
| `arithmetic` | Multi-step numeric drift under low-bit weights |
| `citation` | Article/paragraph/section index shifts (pairs with [`rubric-rag`](https://pypi.org/project/rubric-rag/)) |
| `grammar` | Korean postpositions (조사) & verb endings |
| `json` | Quote/type breakage in structured outputs |
| `refusal` | Abstention → confident hallucination flip |
| `long_ctx` | Needle-in-a-haystack date/code recall |

---

## Roadmap

- [x] `v0.1.0`: Trace schema, aligned `KL`/`JS`/entropy/top-1 flip math, teacher-forced HuggingFace GPU runner, standalone X-ray HTML viewer, 6-axis seed prompts, CI tests.
- [ ] `v0.2.0`: Real `EXAONE-3.5-2.4B` / `Qwen2.5-3B` / `Qwen2.5-7B` runs (`FP16` vs `INT8` vs `NF4` vs `AWQ/GGUF`) on `RTX 4070 SUPER`.
- [ ] `v0.3.0`: Expanded 300–600q Korean diagnostic suite + Korean vs. English calibration ablation (`AWQ`/`GPTQ`).
- [ ] `v0.4.0`: Layer-wise sensitivity scan & mixed-precision recovery report.

---

## Development

```bash
python -m unittest discover -s tests -v
```

## License

MIT © 2026 Seongmin Jang ([@jsm0976](https://github.com/jsm0976))
