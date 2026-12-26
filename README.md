# facet

[![PyPI](https://img.shields.io/pypi/v/facet-llm?color=1d3557)](https://pypi.org/project/facet-llm/)
[![CI](https://github.com/jsm0976/facet/actions/workflows/ci.yml/badge.svg)](https://github.com/jsm0976/facet/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/facet-llm)](https://pypi.org/project/facet-llm/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1e6b52.svg)](LICENSE)

> **Korean LLM quantization collapse analyzer & interactive token-probability X-ray.**

Average benchmark scores hide where quantized models actually break. `facet` compares a full-precision baseline (`FP16`/`BF16`) against quantized runs (`INT8`/`NF4`/`AWQ`/`GGUF`) at the **token probability level** — pinpointing exactly which Korean diagnostic axis (arithmetic, citation, grammar particles, JSON schema, refusal, long-context) flips first — and renders a standalone interactive **X-ray HTML viewer**.

- **Live Real X-ray Demos (`RTX 4070 SUPER 12GB`, 180q):**
  - [`EXAONE-3.5-2.4B-Instruct` (`FP16` vs `NF4`)](https://jsm0976.github.io/demos/facet-xray.html)
  - [`Qwen2.5-3B-Instruct` (`FP16` vs `NF4`)](https://jsm0976.github.io/demos/facet-xray-qwen.html)
- **Zero runtime dependencies** for validation, axis-aware scoring, divergence math (`KL` / `JS` / entropy / top-1 flips), and HTML X-ray rendering.
- **Exact `token_id` teacher-forced scoring** (`--teacher-forcing-from`) keeps true 1:1 token alignment between `FP16` and quantized runs — avoiding BPE byte-fallback drift on Korean tokens.

---

## Real Results — `v0.2.0` (`RTX 4070 SUPER 12GB` · 180 Korean Prompts)

Full reports & interactive HTML viewers are checked into [`results/v0.20/`](results/v0.20/).

| Model | Precision | Aligned Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | Peak VRAM | Free-Gen Acc (`n=180`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct` | `FP16` | 3,229 | — | — | — | — | 4,644 MB | **77.8%** (140/180) |
| `EXAONE-3.5-2.4B-Instruct` | `INT8` | 3,229 | **0.0234** | 0.0855 | 2.3527 | **2.38%** (77) | 3,267 MB (`-29.7%`) | **78.9%** (142/180) |
| `EXAONE-3.5-2.4B-Instruct` | `NF4` | 3,229 | **0.1526** | 0.6961 | **13.9692** | **6.26%** (202) | 2,261 MB (`-51.3%`) | **78.9%** (142/180) |
| `Qwen2.5-3B-Instruct` | `FP16` | 4,056 | — | — | — | — | 5,973 MB | **74.4%** (134/180) |
| `Qwen2.5-3B-Instruct` | `INT8` | 4,056 | **0.1447** | 0.6927 | 12.2492 | **6.93%** (281) | 3,531 MB (`-40.9%`) | **68.9%** (124/180) |
| `Qwen2.5-3B-Instruct` | `NF4` | 4,056 | **0.3425** | 1.6297 | **16.0471** | **10.80%** (438) | 2,192 MB (`-63.3%`) | **73.3%** (132/180) |

*(Methodological note: teacher-forced runs evaluate logits in a single parallel forward pass whereas `FP16` baselines run autoregressive greedy decoding; accordingly, raw `tok/s` in `_fp16_vs_*.md` reports is **not** cited as an autoregressive decoding speedup.)*

### Key Findings

1. **Flat accuracy hides severe probability collapse.** `EXAONE-3.5-2.4B` looks unchanged on average free-gen accuracy from `FP16` → `NF4` (`77.8% → 78.9%`), yet `Max KL` hits **`13.97 nats`**: on `CI11` (expected `§4.3`), `FP16` assigned `87.9%` to `'§'`, while `NF4` dropped `'§'` out of Top-5 entirely (`'**': 17.5%`, `'###': 13.4%`, `'API': 12.2%`).
2. **Korean-native `EXAONE-3.5-2.4B` is far more quantization-robust than `Qwen2.5-3B`.** Under `INT8`, `Qwen2.5-3B` shows **`6.2×` higher Mean KL** (`0.1447` vs `0.0234`) and **`2.9×` higher flip rate** (`6.93%` vs `2.38%`). Even `EXAONE` `NF4` (`0.1526` KL) nearly matches `Qwen2.5-3B` `INT8` (`0.1447` KL) in `1.27 GB` less VRAM.
3. **`INT8` vs `NF4` inversion on `Qwen2.5-3B` structured outputs.** Despite lower Mean KL, `LLM.int8()` dropped `Qwen2.5-3B` free-gen **`json` accuracy by `-20.0 pp`** (`73.3% → 53.3%`) and `citation` by `-10.0 pp` (`90.0% → 80.0%`), whereas `NF4` retained `76.7%` / `90.0%`.
4. **Formatting & EOS tokens flip sharply under `NF4`.** On `Qwen2.5-3B` `AR04`, the numeric comma token dropped from `99.7%` → out of Top-5 (`KL = 16.05`), and on `AR07`, `<|im_end|>` (`99.95%`) flipped to `'2'` (`94.1%`).

### Mean KL by Korean Diagnostic Axis (`FP16` → `NF4`)

| Axis (`n=30` each) | `EXAONE-3.5-2.4B` Mean KL (Flip) | `Qwen2.5-3B` Mean KL (Flip) |
| --- | ---: | ---: |
| `arithmetic` | 0.4513 (18.54%) | **0.8088 (24.11%)** |
| `citation` | **0.5102** (8.14%) | 0.4313 (9.82%) |
| `grammar` | 0.1969 (6.26%) | 0.3396 (15.01%) |
| `long_ctx` | 0.2202 (8.50%) | 0.3138 (10.98%) |
| `json` | 0.0052 (0.37%) | 0.1381 (4.98%) |
| `refusal` | 0.0817 (4.44%) | 0.1306 (4.55%) |

---

## Install

```bash
# PyPI (core analyzer + scorer + X-ray viewer, zero runtime deps)
pip install facet-llm

# From source (includes examples, desktop runner script, and optional GPU extra)
git clone https://github.com/jsm0976/facet.git
cd facet
pip install -e .

# Optional GPU runner (install CUDA PyTorch first on Windows)
pip install torch --index-url https://download.pytorch.org/whl/cu128
pip install -e ".[gpu]"
```

---

## Quickstart

```bash
# Validate the 180-prompt Korean 6-axis diagnostic benchmark
facet validate examples/ko_diagnostic_v1.jsonl

# Compare aligned FP16 vs INT4 traces (with automatic axis scoring)
facet compare examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore

# Render standalone interactive X-ray viewer
facet xray examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore --out out/xray.html
```

On Windows desktops with an NVIDIA GPU, run the one-shot suite documented in [`docs/EXPERIMENTS.md`](docs/EXPERIMENTS.md):

```powershell
.\scripts\run_desktop_suite.ps1 -Quick   # 12-prompt smoke test
.\scripts\run_desktop_suite.ps1          # full 180-prompt suite (EXAONE-3.5-2.4B + Qwen2.5-3B)
```

*(Note: `transformers 5.x` includes native `ExaoneConfig` support — `run_desktop_suite.ps1` runs with `trust_remote_code=False` and `USE_HUB_KERNELS=NO` on Windows.)*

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

- [x] `v0.1.0`: Trace schema, aligned `KL`/`JS`/entropy/top-1 flip math, teacher-forced HuggingFace GPU runner, standalone X-ray HTML viewer, CI tests.
- [x] `v0.1.1`: 180-prompt Korean 6-axis suite (`ko_diagnostic_v1.jsonl`), exact `token_id` teacher-forcing fix, `--chat-template`, axis-aware `facet score` & `facet validate`, matched 128 KO / 128 EN calibration sets (`examples/calib_{ko,en}_128.jsonl`), PyPI Trusted Publishing (`facet-llm`).
- [x] `v0.2.0`: Real `EXAONE-3.5-2.4B` & `Qwen2.5-3B` runs (`FP16` vs `INT8` vs `NF4`) on `RTX 4070 SUPER 12GB`, checked-in reports & live interactive X-ray demos.
- [ ] `v0.3.0`: `7B`/`8B` runs + Korean vs. English calibration ablation (`AWQ`/`GPTQ`).
- [ ] `v0.4.0`: Layer-wise sensitivity scan & mixed-precision recovery report.

---

## Development

```bash
python scripts/build_ko_diagnostic.py
python scripts/build_calibration_sets.py
python -m unittest discover -s tests -v
```

## License

MIT © 2026 Seongmin Jang ([@jsm0976](https://github.com/jsm0976))
