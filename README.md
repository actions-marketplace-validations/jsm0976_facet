# facet

[![PyPI](https://img.shields.io/pypi/v/facet-llm?color=1d3557)](https://pypi.org/project/facet-llm/)
[![CI](https://github.com/jsm0976/facet/actions/workflows/ci.yml/badge.svg)](https://github.com/jsm0976/facet/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/facet-llm)](https://pypi.org/project/facet-llm/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1e6b52.svg)](LICENSE)

> **Korean LLM quantization collapse analyzer & interactive token-probability X-ray.**

Average benchmark scores hide where quantized models actually break. `facet` compares a full-precision baseline (`FP16`/`BF16`) against quantized runs (`INT8`/`NF4`/`AWQ`/`GGUF`) at the **token probability level** — pinpointing exactly which Korean diagnostic axis (arithmetic, citation, grammar particles, JSON schema, refusal, long-context) flips first — then scans **layer sensitivity**, measures **mixed-precision recovery**, and renders standalone interactive **X-ray & Matrix HTML dashboards**.

- **Live Real X-ray Demos (`RTX 4070 SUPER 12GB`, 180q):**
  - [`EXAONE-3.5-2.4B-Instruct` (`FP16` vs `NF4`)](https://jsm0976.github.io/demos/facet-xray.html)
  - [`Qwen2.5-3B-Instruct` (`FP16` vs `NF4`)](https://jsm0976.github.io/demos/facet-xray-qwen.html)
  - [`v0.2.0` Unified Matrix Dashboard](https://jsm0976.github.io/demos/facet-matrix.html)
- **Zero runtime dependencies** for validation, axis-aware scoring, divergence math (`KL` / `JS` / entropy / top-1 flips), matrix aggregation, recovery reports, and HTML X-ray rendering.
- **Exact `token_id` teacher-forced scoring** (`--teacher-forcing-from`) keeps true 1:1 token alignment between `FP16`/`BF16` and quantized runs — avoiding BPE byte-fallback drift on Korean tokens.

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

*(Methodological note: teacher-forced runs evaluate logits in a single parallel forward pass whereas `FP16`/`BF16` baselines run autoregressive greedy decoding; raw `tok/s` in `_vs_*.md` reports is **not** cited as an autoregressive decoding speedup.)*

---

## Real Results — `v0.3.0` (60q Hard Stress Suite v2 · Scale Sweep up to 7.8B)

Full reports & matrix dashboard: [`results/v0.30/`](results/v0.30/) ([`matrix.md`](results/v0.30/matrix.md)).

| Run (`examples/ko_diagnostic_v2.jsonl`) | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | Peak VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · INT8` | 1,760 | **0.0168** | 0.0581 | **0.92** | **1.76%** (31) | 3,329 MB (`-28.6%`) | 71.7% → 71.7% |
| `EXAONE-3.5-2.4B-Instruct · NF4` | 1,760 | 0.1023 | 0.5702 | 9.47 | 5.74% (101) | 2,322 MB (`-50.2%`) | 71.7% → 70.0% |
| `EXAONE-3.5-7.8B-Instruct · NF4` | 1,674 | **0.0702** | 0.3296 | 9.70 | **2.93%** (49) | 7,018 MB (`-29.9%`) | 70.0% → 68.3% |
| `Qwen2.5-3B-Instruct · INT8` | 1,746 | 0.1801 | 0.7917 | 16.12 | 6.36% (111) | 3,566 MB (`-40.5%`) | 63.3% → 60.0% |
| `Qwen2.5-3B-Instruct · NF4` | 1,746 | 0.3559 | 1.7169 | 16.12 | 11.11% (194) | 2,226 MB (`-62.9%`) | 63.3% → 66.7% |
| `Qwen2.5-7B-Instruct · INT8` | 1,225 | **0.0549** | 0.1239 | 16.12 | **3.51%** (43) | 8,918 MB (`-8.6%`) | 68.3% → 70.0% |
| `Qwen2.5-7B-Instruct · NF4` | 1,225 | 0.1686 | 0.5382 | 16.12 | 7.67% (94) | 5,614 MB (`-42.4%`) | 68.3% → 70.0% |

*(7B/7.8B baselines use `BF16` via CPU offload on 64 GB RAM. `EXAONE-3.5-7.8B · INT8` was omitted because available free VRAM was ~10.4 GB / 12 GB, below `bitsandbytes`'s no-offload fit threshold.)*

- **623 top-1 flip taxonomy (`v0.30`):** `byte_fallback_garble` **16.2%** (101), `korean_particle` **9.3%** (58), `digit_shift` **8.7%** (54), `markdown_format` 2.2%, `leading_whitespace` 2.2%, `eos_stop` 1.4%, `numeric_punctuation` 0.8%, `section_symbol` 0.3%, `lexical_other` 58.7%.
- **Scaling helps Mean KL, not necessarily worst-case spikes:** `Qwen2.5-7B` slashes Mean KL vs `Qwen2.5-3B` by `3.3×` (`INT8`) and `2.1×` (`NF4`), yet still hits `Max KL = 16.12` on single Korean byte-fallback/citation spikes.

---

## Real Results — `v0.4.0` (Layer Sensitivity, Mixed-Precision Recovery & KO vs EN Calibration)

Full reports & unified dashboard: [`results/v0.40/`](results/v0.40/) ([`matrix.md`](results/v0.40/matrix.md)).

### 1. Cross-Scale Layer Sensitivity (`NF4` → single group kept in `FP16`)

Measured with `facet layer-scan` (static weight VRAM delta after `gc.collect()`). `embed` and `lm_head` are already kept in `FP16` by default in `bitsandbytes` (`0.0000` KL drop).

| Model | #1 Group (Share) | #2 Group (Share) | #3 Group (Share) | Weight VRAM / 4-layer group |
| --- | --- | --- | --- | ---: |
| [`EXAONE-3.5-2.4B-Instruct`](results/v0.40/exaone-3-5-2-4b-instruct_layer_scan.md) | **`first_4`** (`66.3%`, `+0.0164`) | `middle` (`31.9%`, `+0.0079`) | `last_4` (`1.8%`, `+0.0005`) | `+958 MB` |
| [`Qwen2.5-3B-Instruct`](results/v0.40/qwen2-5-3b-instruct_layer_scan.md) | **`first_4`** (`52.8%`, `+0.0779`) | `last_4` (`29.9%`, `+0.0441`) | `middle` (`17.3%`, `+0.0255`) | `+441 MB` |
| [`Qwen2.5-7B-Instruct`](results/v0.40/qwen2-5-7b-instruct_layer_scan.md) | **`last_4`** (`49.6%`, `+0.0331`) | `first_4` (`27.8%`, `+0.0185`) | `middle` (`22.5%`, `+0.0150`) | `+1,330 MB` |

> **Finding:** On `2.4B`/`3B`, the **first 4 layers** dominate quantization recovery (`52.8–66.3%`), whereas on **`Qwen2.5-7B`**, the #1 bottleneck **flips to `last_4` (`49.6%`)**.

### 2. Mixed-Precision Recovery (`facet run-hf --keep-fp16` · 60q v2)

| Model | Config | Mean KL | Δ vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B` | `nf4` | 0.1023 | — | 0.5702 | 9.47 | 5.74% (101) | — | 2,322 MB | — |
| `EXAONE-3.5-2.4B` | `nf4+first_4` | **0.0776** | **`-24.2%`** | 0.4571 | **4.33** | 5.23% (92) | `-0.51 pp` | 3,272 MB | `+949 MB` |
| `EXAONE-3.5-2.4B` | `nf4+first_4+mid` | **0.0624** | **`-39.0%`** | **0.3033** | **4.34** | **4.26%** (75) | **`-1.48 pp`** | 4,220 MB | `+1,898 MB` |
| `Qwen2.5-3B` | `nf4` | 0.3559 | — | 1.7169 | 16.12 | 11.11% (194) | — | 2,226 MB | — |
| `Qwen2.5-3B` | `nf4+first_4` | **0.3230** | **`-9.3%`** | 1.5229 | 15.96 | 10.25% (179) | `-0.86 pp` | 2,660 MB | `+434 MB` |
| `Qwen2.5-3B` | `nf4+first_4+last_4` | **0.2926** | **`-17.8%`** | **1.4566** | 15.95 | **9.97%** (174) | **`-1.15 pp`** | 3,096 MB | `+870 MB` |

*(Full reports: [`exaone-2-4b_recovery.md`](results/v0.40/exaone-2-4b_recovery.md), [`qwen-3b_recovery.md`](results/v0.40/qwen-3b_recovery.md). At `n=60`, greedy free-gen pass@1 shows small-sample noise — e.g. `EXAONE` `70.0% → 66.7% → 65.0%`, `Qwen` `66.7% → 63.3% → 66.7%` — reinforcing why aligned token-level KL/flips are needed alongside pass@1.)*

### 3. KO vs. EN Calibration Ablation (Pure-PyTorch AWQ-style INT4)

Using [`scripts/run_calib_ptq_ablation.py`](scripts/run_calib_ptq_ablation.py) (simulated group-128 asymmetric INT4 with AWQ-style activation-aware per-channel scaling, `alpha=0.5`, matched zero-leakage `calib_{ko,en}_128.jsonl` — pure PyTorch, no `autoawq`/`gptqmodel` build dependency on Windows Python 3.14):

| Model | `rtn4` (uncalib) | `awq-en-128` | `awq-ko-128` | Key Axis Finding |
| --- | ---: | ---: | ---: | --- |
| [`EXAONE-3.5-2.4B`](results/v0.40/exaone-2-4b_calib_ablation.md) | 0.1755 (`Max 13.07`) | 0.1235 (`-29.6%`, `Max 15.44`) | **0.0960 (`-45.3%`, `Max 4.79`)** | Korean-native model responds strongly to KO calibration (**Max KL cut >3× vs EN**; `long_ctx` `0.2205 → 0.1352`, `grammar` `0.3839 → 0.1813`) |
| [`Qwen2.5-3B`](results/v0.40/qwen-3b_calib_ablation.md) | 0.6130 (`15.69%` flip) | **0.3858 (`-37.1%`, `10.54%`)** | 0.4451 (`-27.4%`, `12.54%`) | Multilingual model favors EN overall at fixed `alpha=0.5`, while KO still beats EN on `grammar` (`2.0507 → 1.4347`) and `json` (`0.2123 → 0.1138`) |

---

## Real Results — `v0.5.0` (Projection Sensitivity, Pareto Recommender & AWQ Grid-Search Calibration)

Full reports & JSON scan outputs: [`results/v0.50/`](results/v0.50/).

### 1. Pareto Mixed-Precision Recovery (`facet layer-scan --preset projections` → `facet recommend`)

Instead of keeping entire 4-layer blocks in `FP16`, `facet recommend --budget-mb` selects the highest-efficiency non-overlapping projection subset (`down_proj`, `o_proj`, `attn`, `mlp`) and outputs both `--keep-fp16` flags and `llama.cpp --override-tensor` regex hints.

| Model | Config | Mean KL | Δ vs Uniform | p95 KL | Max KL | Top-1 Flip | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B` | `nf4` | 0.1023 | — | 0.5702 | 9.47 | 5.74% (101) | 2,322 MB | — |
| `EXAONE-3.5-2.4B` | **`nf4+first_4:down_proj,o_proj`** | **0.0825** | **`-19.4%`** | **0.4164** | **4.16** | **5.06%** (89) | 2,653 MB | **`+331 MB`** |
| `EXAONE-3.5-2.4B` | `nf4+first_4` (full block) | 0.0776 | `-24.2%` | 0.4571 | 4.33 | 5.23% (92) | 3,272 MB | `+949 MB` |
| `Qwen2.5-3B` | `nf4` | 0.3559 | — | 1.7169 | 16.12 | 11.11% (194) | 2,226 MB | — |
| `Qwen2.5-3B` | **`nf4+first_4:attn,last_4:attn`** | **0.3290** | **`-7.6%`** | 1.5805 | **15.62** | 10.65% (186) | 2,328 MB | **`+103 MB`** |
| `Qwen2.5-3B` | `nf4+first_4` (full block) | 0.3230 | `-9.3%` | 1.5229 | 15.96 | 10.25% (179) | 2,660 MB | `+434 MB` |

> **Key finding:** On `EXAONE-2.4B`, keeping only `first_4:down_proj,o_proj` uses **`-65%` less extra VRAM** than full `first_4` (`+331` vs `+949 MB`) while delivering **better `p95 KL` (`0.4164` vs `0.4571`), `Max KL` (`4.16` vs `4.33`), and fewer flips (`89` vs `92`)**. On `Qwen2.5-3B`, `first_4:attn,last_4:attn` recovers **82% of full `first_4`'s KL drop in just `+103 MB` (`-76%` VRAM)**! On `Qwen2.5-7B`, [`qwen-7b_recommend.md`](results/v0.50/qwen-7b_recommend.md) identifies `last_4:down_proj,last_4:attn,first_4:o_proj` (`+650 MB`, est. `+0.0556` KL drop — `1.7×` full `last_4`'s estimate in half the VRAM).

### 2. True AWQ Per-Layer MSE Grid-Search Calibration (`KO` vs `EN` vs `KO+EN` 50:50)

Upgraded [`scripts/run_calib_ptq_ablation.py`](scripts/run_calib_ptq_ablation.py) with `--grid-search` (`α ∈ {0.0, 0.2, 0.4, 0.6, 0.8}` per linear layer minimizing output MSE) and matched 50:50 mixed [`examples/calib_ko_en_128.jsonl`](examples/calib_ko_en_128.jsonl) (zero leakage against both `v1` and `v2`):

| Model | `rtn4` | `awq-en-128` | `awq-ko-128` | `awq-ko-en-128` |
| --- | ---: | ---: | ---: | ---: |
| [`EXAONE-3.5-2.4B`](results/v0.50/exaone-2-4b_grid_calib_ablation.md) | 0.1755 (`6.82%` flip) | 0.1211 (`-31.0%`, `5.97%`) | 0.1053 (`-40.0%`, `5.62%`, **`Max 5.81`**) | **0.1028 (`-41.4%`, `p95 0.5137`, `5.23%` flip)** |
| [`Qwen2.5-3B`](results/v0.50/qwen-3b_grid_calib_ablation.md) | 0.6130 (`15.69%` flip) | 0.4452 (`-27.4%`, `12.31%`) | **0.3579 (`-41.6%`, `12.03%`)** | 0.3995 (`-34.8%`, **`p95 1.7180`, `11.34%` flip**) |

> **Reversal vs fixed `α=0.5`:** With per-layer MSE grid search (`α* ≈ 0.38–0.47`), **`awq-ko-128` beats `awq-en-128` on BOTH models** (including `Qwen2.5-3B`, reversing the `v0.4.0` fixed-`α` result!), and **50:50 mixed `awq-ko-en-128`** achieves the **lowest Top-1 Flip Rate and lowest `p95 KL` on both models** while eliminating `Qwen2.5-3B`'s `grammar` spike (`2.2806 → 0.8436`).

---

## Real Results — `v0.6.0` (Real GGUF `llama.cpp` `b13747` & `llama-imatrix` `IQ4_XS` Ablation)

Measured via zero-dependency [`facet run-api --backend llama-cpp`](src/facet/runner_api.py) using KV-cached exact token-position teacher forcing (with `<byte:id>` placeholder preservation for `llama-server`'s omitted invalid-UTF-8 split-byte tokens) on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts). Full reports & interactive matrix: [`results/v0.60/`](results/v0.60/) ([`matrix.md`](results/v0.60/matrix.md)).

### 1. Real GGUF vs `bitsandbytes` (`60q v2` on `RTX 4070 SUPER 12GB`)

| Model | Format / Quant | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM Delta | Free-Gen Acc |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B` | `GGUF Q8_0` | **0.0040** | **0.0044** | **0.66** | **0.74%** (13) | 2,986 MB (`-41.9%`) | 71.7% → **71.7%** |
| `EXAONE-3.5-2.4B` | `GGUF Q5_K_M` | 0.0279 | 0.0860 | 8.31 | 2.78% (49) | 2,196 MB (`-57.3%`) | 71.7% → 68.3% |
| `EXAONE-3.5-2.4B` | `GGUF IQ4_XS (en imatrix)` | **0.0491** | 0.2558 | **2.75** | **3.47%** (61) | 1,823 MB (`-64.5%`) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B` | `GGUF Q4_K_M` | 0.1111 | 0.2889 | 16.12 | 4.43% (78) | 1,970 MB (`-61.7%`) | 71.7% → 70.0% |
| `Qwen2.5-3B` | `GGUF Q8_0` | **0.0369** | **0.0348** | **7.76** | **2.12%** (32) | 3,526 MB (`-43.7%`) | 65.0% → 61.7% |
| `Qwen2.5-3B` | `GGUF Q5_K_M` | 0.1262 | 0.3582 | 16.12 | 4.38% (66) | 2,494 MB (`-60.2%`) | 65.0% → **65.0%** |
| `Qwen2.5-3B` | `GGUF Q4_K_M` | **0.2257** | 0.9148 | 16.12 | **6.83%** (103) | 2,240 MB (`-64.2%`) | 65.0% → 63.3% |

> **Key finding:** On the same 60-prompt Korean stress suite, `llama.cpp` **`Q8_0`** cuts Mean KL by **`4.2×` (`EXAONE`: `0.0168 → 0.0040`)** and **`4.9×` (`Qwen2.5-3B`: `0.1801 → 0.0369`)** versus `bitsandbytes LLM.int8()`, and `Q4_K_M` cuts `Qwen2.5-3B` Mean KL by **`1.58×`** versus `NF4` (`0.3559 → 0.2257`).

### 2. Real Packed `llama-imatrix` `IQ4_XS` Ablation (`EXAONE-3.5-2.4B`, `1.40 GB`, `4.53 BPW`)

| Config ([`exaone-2-4b_imatrix_recovery.md`](results/v0.60/exaone-2-4b_imatrix_recovery.md)) | Mean KL | Δ vs `none` | p95 KL | Max KL | Top-1 Flip | Free-Gen Acc | Notable Axes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `iq4_xs_none` (no imatrix) | 0.0912 | — | 0.4167 | 16.12 | 4.09% (72) | 66.7% | — |
| **`iq4_xs_en`** | **0.0491** | **`-46.2%`** | **0.2558** | **2.75** | **3.47%** (61) | **70.0%** | `grammar` 0.0977 · `arithmetic` 0.0912 |
| `iq4_xs_ko` | 0.0559 | `-38.7%` | 0.2646 | 9.73 | 3.92% (69) | 66.7% | **`refusal` 0.0169 · `long_ctx` 0.0541 · `json` 0.0056** |
| `iq4_xs_ko_en` | 0.0587 | `-35.6%` | 0.2924 | 9.22 | 4.43% (78) | **70.0%** | `long_ctx` 0.0575 · `arithmetic` 0.0924 |

> Every `imatrix` `IQ4_XS` build (`1.83 GB` VRAM) **substantially outperforms `Q4_K_M` (`0.1111` KL, `1.97 GB` VRAM)** — `iq4_xs_en` cuts KL by **`2.26×`** vs `Q4_K_M` and **`2.08×`** vs `bitsandbytes NF4`! While `en` won Mean KL overall at this small 5-chunk (`n_ctx=512`) calibration size, `ko` beat `en` on `refusal` (`0.0169` vs `0.0313`), `long_ctx` (`0.0541` vs `0.0638`), and `json` (`0.0056` vs `0.0058`).

---

## Install

```bash
# PyPI (core analyzer + scorer + X-ray + matrix + recovery, zero runtime deps)
pip install facet-llm

# From source (includes examples, desktop runner scripts, and optional GPU extra)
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
# Validate diagnostic prompt suites (v1: 180q, v2: 60q hard stress)
facet validate examples/ko_diagnostic_v1.jsonl
facet validate examples/ko_diagnostic_v2.jsonl

# Compare aligned FP16 vs INT4 traces (with automatic axis scoring)
facet compare examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore

# Render standalone interactive X-ray viewer
facet xray examples/sample_fp16.jsonl examples/sample_int4.jsonl --autoscore --out out/xray.html

# Aggregate multiple HTML/JSON comparison reports into a unified matrix dashboard
facet matrix results/v0.20 --format md
facet matrix results/v0.40 --pattern "*_v2_fp16_vs_*.html" --format html --out out/matrix.html

# Zero-dependency GGUF / llama-server or OpenAI-compatible API runner
facet run-api --base-url http://127.0.0.1:8080 --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF --precision bf16 --prompts examples/ko_diagnostic_v2.jsonl --out out/base.jsonl
facet run-api --base-url http://127.0.0.1:8080 --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF --precision q4_k_m --prompts examples/ko_diagnostic_v2.jsonl --teacher-forcing-from out/base.jsonl --out out/q4_tf.jsonl

# Layer sensitivity scan, Pareto recommendation & mixed-precision NF4 run
facet layer-scan --model Qwen/Qwen2.5-3B-Instruct --baseline runs/v0.30/qwen2-5-3b-instruct_v2_fp16.jsonl --preset projections --precision nf4 --out out/proj_scan.md --json-out out/proj_scan.json
facet recommend out/proj_scan.json --budget-mb 500 --num-layers 36 --out out/recommend.md
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts examples/ko_diagnostic_v2.jsonl --precision nf4 --keep-fp16 first_4:attn,last_4:attn --teacher-forcing-from runs/v0.30/qwen2-5-3b-instruct_v2_fp16.jsonl --out out/mixed_tf.jsonl

# Compare uniform vs mixed-precision recovery (zero deps, Windows-safe `label=tf[,free]`)
facet recovery --baseline base.jsonl --run nf4=nf4_tf.jsonl,nf4_free.jsonl --run nf4+first_4=mp_tf.jsonl,mp_free.jsonl --out out/recovery.md
```

On Windows desktops with an NVIDIA GPU:

```powershell
.\scripts\run_desktop_suite.ps1 -Quick          # 12-prompt smoke test
.\scripts\run_desktop_suite.ps1                 # v0.2.0 180q suite (EXAONE-2.4B + Qwen2.5-3B)
.\scripts\run_desktop_v030.ps1 -RunLayerScan    # v0.3.0 60q stress suite + layer scan
python scripts/run_calib_ptq_ablation.py --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct --baseline runs/v0.30/exaone-3-5-2-4b-instruct_v2_fp16.jsonl --out-dir runs/v0.40
```

*(Note: `transformers 5.x` includes native `ExaoneConfig` support — scripts run with `trust_remote_code=False` and `USE_HUB_KERNELS=NO` on Windows.)*

---

## Roadmap

- [x] `v0.1.0`: Trace schema, aligned `KL`/`JS`/entropy/top-1 flip math, teacher-forced HuggingFace GPU runner, standalone X-ray HTML viewer, CI tests.
- [x] `v0.1.1`: 180-prompt Korean 6-axis suite (`ko_diagnostic_v1.jsonl`), exact `token_id` teacher-forcing fix, `--chat-template`, axis-aware `facet score` & `facet validate`, matched 128 KO / 128 EN calibration sets (`examples/calib_{ko,en}_128.jsonl`), PyPI Trusted Publishing (`facet-llm`).
- [x] `v0.2.0`: Real `EXAONE-3.5-2.4B` & `Qwen2.5-3B` runs (`FP16` vs `INT8` vs `NF4`) on `RTX 4070 SUPER 12GB`, checked-in reports & live interactive X-ray demos.
- [x] `v0.2.1` / `v0.2.2`: 3-column interactive X-ray workbench, `facet matrix` dashboard, flip taxonomy, 60q hard stress suite (`ko_diagnostic_v2.jsonl`).
- [x] `v0.3.0`: `7B`/`7.8B` scale sweep (`Qwen2.5-7B` INT8/NF4, `EXAONE-3.5-7.8B` NF4) + pure-PyTorch AWQ-style KO vs EN calibration ablation (`calib_{ko,en}_128.jsonl`).
- [x] `v0.4.0` / `v0.4.1`: Cross-scale layer sensitivity scan (`2.4B`/`3B`/`7B`), `--keep-fp16` mixed-precision CLI, `facet recovery` report generator (with POSIX & Windows path parsing fix in `v0.4.1`), and real mixed-precision recovery benchmarks (`-17.8%` to `-39.0%` Mean KL).
- [x] `v0.5.0`: Projection-level sensitivity scan (`--preset projections`), Pareto budget optimizer (`facet recommend --budget-mb` with `llama.cpp --override-tensor` regex hints), 50:50 mixed `calib_ko_en_128.jsonl`, and per-layer AWQ MSE grid-search calibration ablation (`results/v0.50/`).
- [x] `v0.6.0`: Zero-dependency `facet run-api` (`llama-cpp` KV-cached teacher forcing w/ UTF-8 split-byte alignment + `openai` backend), real `GGUF` (`Q8_0`/`Q5_K_M`/`Q4_K_M`) benchmarks, and real packed `llama-imatrix` `IQ4_XS` (`none`/`en`/`ko`/`ko_en`) ablation (`results/v0.60/`).
- [ ] `v0.7.0`: KV-cache quantization diagnostics, `facet gate` CI regression gate, and unified Pareto/heatmap matrix dashboard v2.

---

## Development

```bash
python scripts/build_ko_diagnostic.py
python scripts/build_ko_diagnostic_v2.py
python scripts/build_calibration_sets.py
python -m unittest discover -s tests -v
```

## License

MIT © 2026 Seongmin Jang ([@jsm0976](https://github.com/jsm0976))
