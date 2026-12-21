# facet

[![PyPI](https://img.shields.io/pypi/v/facet-llm?color=1d3557)](https://pypi.org/project/facet-llm/)
[![CI](https://github.com/jsm0976/facet/actions/workflows/ci.yml/badge.svg)](https://github.com/jsm0976/facet/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/facet-llm)](https://pypi.org/project/facet-llm/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1e6b52.svg)](LICENSE)

> **Korean LLM quantization collapse analyzer & interactive token-probability X-ray.**

Average benchmark scores hide where quantized models actually break. `facet` compares a full-precision baseline (`FP16`/`BF16`) against quantized runs (`INT8`/`NF4`/`AWQ`/`GGUF`) at the **token probability level** — pinpointing exactly which Korean diagnostic axis (arithmetic, citation, grammar particles, JSON schema, refusal, long-context) flips first — and renders a standalone interactive **X-ray HTML viewer**.

- **Zero runtime dependencies** for validation, axis-aware scoring, divergence math (`KL` / `JS` / entropy / top-1 flips), and HTML X-ray rendering.
- **Exact `token_id` teacher-forced scoring** (`--teacher-forcing-from`) keeps true 1:1 token alignment between `FP16` and quantized runs — avoiding BPE byte-fallback drift on Korean tokens.
- **Designed for consumer GPUs** (e.g., `RTX 4070 SUPER 12GB` / `Colab T4 16GB`).

---

## Install

```bash
# PyPI (core analyzer + scorer + X-ray viewer, zero runtime deps)
pip install facet-llm

# From source (includes examples, desktop runner script, and optional GPU extra)
git clone https://github.com/jsm0976/facet.git
cd facet
pip install -e .

# Optional GPU runner (for RTX 4070 SUPER / CUDA)
pip install -e ".[gpu]"
```

---

## Quickstart (preview with included synthetic trace)

```bash
# Validate the 180-prompt Korean 6-axis diagnostic benchmark
facet validate examples/ko_diagnostic_v1.jsonl

# Compare aligned FP16 vs INT4 traces (with automatic axis scoring)
facet compare examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore

# Render standalone interactive X-ray viewer
facet xray examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore --out out/xray.html
```

*(Note: `examples/sample_*.jsonl` are small **synthetic** preview traces labeled `"synthetic": true` so you can inspect the interface before running real GPU models.)*

---

## Running real experiments on RTX 4070 SUPER (12GB)

See [`docs/EXPERIMENTS.md`](docs/EXPERIMENTS.md) for the full VRAM budget and ablation protocol.

```powershell
# 12-prompt smoke test (~1 min)
.\scripts\run_desktop_suite.ps1 -Quick

# Full 180-prompt Korean 6-axis suite (EXAONE-3.5-2.4B + Qwen2.5-3B)
.\scripts\run_desktop_suite.ps1
```

Each model runs **two tracks**:
1. **Free generation (`_free.jsonl`)** — measures real task accuracy (`pass@1`), `TTFT`, `tok/s`, and peak `VRAM`.
2. **Teacher-forced aligned scoring (`_tf.jsonl`)** — evaluates quantized probabilities at exact baseline `token_id` positions for drift-free `KL`/`JS`/top-1 flip metrics.

---

## 6-Axis Korean Diagnostic Suite (`examples/ko_diagnostic_v1.jsonl`)

180 prompts (**30 per axis**, deterministically built via `scripts/build_ko_diagnostic.py`):

| Axis | n | Failure mode targeted |
| --- | ---: | --- |
| `arithmetic` | 30 | Multi-step numeric drift under low-bit weights |
| `citation` | 30 | Article/paragraph/section index shifts (`제X조 제Y항`, `§X.Y`) |
| `grammar` | 30 | Korean postpositions (조사) & spelling traps |
| `json` | 30 | Quote/type breakage in strict JSON outputs |
| `refusal` | 30 | Abstention → confident hallucination flip |
| `long_ctx` | 30 | Needle-in-a-haystack recall (early / mid / late positions) |

---

## Roadmap

- [x] `v0.1.0`: Trace schema, aligned `KL`/`JS`/entropy/top-1 flip math, teacher-forced HuggingFace GPU runner, standalone X-ray HTML viewer, 6-axis seed prompts, CI tests.
- [x] `v0.1.1`: 180-prompt Korean 6-axis suite (`ko_diagnostic_v1.jsonl`), exact `token_id` teacher-forcing fix, `--chat-template`, axis-aware `facet score` & `facet validate`, desktop runner (`scripts/run_desktop_suite.ps1`), experiment protocol (`docs/EXPERIMENTS.md`), matched 128 KO / 128 EN calibration sets (`examples/calib_{ko,en}_128.jsonl`), PyPI Trusted Publishing workflow (`publish.yml` → `facet-llm`).
- [ ] `v0.2.0`: Real `EXAONE-3.5-2.4B` / `Qwen2.5-3B` runs (`FP16` vs `INT8` vs `NF4`) on `RTX 4070 SUPER`.
- [ ] `v0.3.0`: `7B`/`8B` runs + Korean vs. English calibration ablation (`AWQ`/`GPTQ`).
- [ ] `v0.4.0`: Layer-wise sensitivity scan & mixed-precision recovery report.

---

## Development

```bash
python scripts/build_ko_diagnostic.py
python -m unittest discover -s tests -v
```

## License

MIT © 2026 Seongmin Jang ([@jsm0976](https://github.com/jsm0976))
