# facet

[![PyPI](https://img.shields.io/pypi/v/facet-llm?color=1d3557)](https://pypi.org/project/facet-llm/)
[![CI](https://github.com/jsm0976/facet/actions/workflows/ci.yml/badge.svg)](https://github.com/jsm0976/facet/actions/workflows/ci.yml)
[![Python](https://img.shields.io/pypi/pyversions/facet-llm)](https://pypi.org/project/facet-llm/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1e6b52.svg)](LICENSE)

> **Korean LLM quantization collapse analyzer & interactive token-probability X-ray.**

Average benchmark scores hide where quantized models actually break. `facet` compares a full-precision baseline (`FP16`/`BF16`) against quantized runs (`INT8`/`NF4`/`AWQ`/`GGUF`) at the **token probability level** — pinpointing exactly which Korean diagnostic axis (arithmetic, citation, grammar particles, JSON schema, refusal, long-context) flips first — then scans **layer sensitivity**, measures **mixed-precision recovery**, and renders standalone interactive **X-ray & Matrix HTML dashboards**.

- **Live Real X-ray Demos (`RTX 4070 SUPER 12GB`):**
  - [`v0.9.5` Unified Matrix Dashboard (44 runs · 3 model families · Pareto + Layer Heatmap)](https://jsm0976.github.io/demos/facet-matrix.html)
  - [`Qwen2.5-3B-Instruct` (`FP16` vs `KIVI+Sink INT4 KV`)](https://jsm0976.github.io/demos/facet-xray-kivi.html)
  - [`EXAONE-3.5-2.4B-Instruct` (`FP16` vs `NF4`, 180q)](https://jsm0976.github.io/demos/facet-xray.html)
  - [`Qwen2.5-3B-Instruct` (`FP16` vs `NF4`, 180q)](https://jsm0976.github.io/demos/facet-xray-qwen.html)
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

## Real Results — `v0.7.0` (KV-Cache Quantization Diagnostics, CI Gate & Unified Matrix v2)

Full reports, CI gate examples, and unified 26-run cross-format Pareto dashboard: [`results/v0.70/`](results/v0.70/) ([`all_formats_matrix.md`](results/v0.70/all_formats_matrix.md), [`all_formats_matrix.html`](results/v0.70/all_formats_matrix.html)).

### 1. KV-Cache Quantization (`--kv-cache int8|int4` · Simulated Per-Token Asymmetric Fake Quant)

Evaluated via `_FakeQuantDynamicCache` (per-token, per-head asymmetric uniform min-max quantization along `head_dim`, `qmax=255` for `INT8` / `qmax=15` for `INT4`) on both the **18-prompt Korean needle-in-a-haystack suite** ([`examples/ko_longctx_v1.jsonl`](examples/ko_longctx_v1.jsonl), ~1.5K/2.5K/3.5K tokens) and **60q hard stress suite v2**.

*(Methodological note: fake quantization stores dequantized FP16 tensors in `DynamicCache`, so `fp16+kv_int8` and `fp16+kv_int4` report identical peak VRAM to `fp16` — they isolate **precision/accuracy impact**, while `nf4+kv_int4` shows real weight-VRAM savings.)*

| Model | Suite | Config | Mean KL | p95 KL | Max KL | Top-1 Flip | Free-Gen Acc | Peak VRAM |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B` | `long_ctx` (18q) | `fp16+kv_int8` | **0.0000** | 0.0002 | 0.00 | **0.00%** (0) | **100.0%** | 7,757 MB |
| `EXAONE-3.5-2.4B` | `long_ctx` (18q) | `fp16+kv_int4` | **0.0031** | 0.0237 | 0.05 | **0.00%** (0) | **100.0%** | 7,757 MB |
| `EXAONE-3.5-2.4B` | `long_ctx` (18q) | `nf4+kv_int4` | **0.0095** | 0.0500 | 0.22 | **0.00%** (0) | **100.0%** | 5,688 MB (`-2,069 MB`) |
| `EXAONE-3.5-2.4B` | `60q v2` | `fp16+kv_int8` | **0.0015** | 0.0015 | 0.57 | **0.28%** (5) | **71.7%** | 4,698 MB |
| `EXAONE-3.5-2.4B` | `60q v2` | `fp16+kv_int4` | 0.1202 | 0.6056 | 8.58 | 5.74% (101) | 61.7% | 4,698 MB |
| `EXAONE-3.5-2.4B` | `60q v2` | `nf4+kv_int4` | 0.2294 | 1.1240 | 13.89 | 7.56% (133) | 65.0% | 2,243 MB (`-2,455 MB`) |
| `Qwen2.5-3B` | `long_ctx` (18q) | `fp16+kv_int8` | **0.0001** | 0.0001 | 0.00 | **0.00%** (0) | **100.0%** | 9,094 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | **`fp16+kv_int4`** | **15.8555** | 16.1181 | 16.12 | **100.00%** (107) | **0.0%** | 9,094 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | **`nf4+kv_int4`** | **16.1150** | 16.1181 | 16.12 | **100.00%** (107) | **0.0%** | 5,174 MB (`-3,920 MB`) |
| `Qwen2.5-3B` | `60q v2` | `fp16+kv_int8` | **0.0277** | 0.0398 | 16.12 | **1.95%** (34) | **68.3%** | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | **`fp16+kv_int4`** | **10.0005** | 16.1181 | 16.12 | **79.15%** (1,382) | **3.3%** | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | **`nf4+kv_int4`** | **9.7299** | 16.1180 | 16.12 | **77.49%** (1,353) | **3.3%** | 2,131 MB (`-3,917 MB`) |

> **Key finding:** **`INT8` KV-cache** is virtually lossless on both architectures (`0.0000–0.0001` KL on `long_ctx`, `0.0015–0.0277` KL on `60q v2`). By contrast, naive uncalibrated per-token **`INT4` KV-cache** stays intact on `EXAONE-2.4B` long-context retrieval (`0.0031–0.0095` KL, `0` flips, `100%` Acc) while **catastrophically collapsing `Qwen2.5-3B`** (`10.00–16.12` KL, `77–100%` flips, `0.0–3.3%` Acc) across all 6 diagnostic axes — demonstrating why `Qwen2.5` attention requires channel-wise key quantization or outlier protection at 4-bit KV precision.

### 2. CI Regression Gate (`facet gate`) & Unified Matrix Dashboard v2

- **`facet gate`** reads a comparison report (`--from-report`) or aligned trace pair and enforces `--max-mean-kl`, `--max-flip-rate`, and repeatable `--max-axis-kl AXIS=LIMIT`, exiting `0` on **PASS** and `1` on **FAIL** for GitHub Actions/CI pipelines:
  - [`gate_pass_exaone_q8.md`](results/v0.70/gate_pass_exaone_q8.md): `EXAONE-2.4B Q8_0` (`mean_kl 0.0040 <= 0.05`, `flip 0.74% <= 2%`, `citation 0.0037 <= 0.05`) → **✅ PASS (exit `0`)**.
  - [`gate_fail_qwen_nf4.md`](results/v0.70/gate_fail_qwen_nf4.md): `Qwen2.5-3B NF4` (`mean_kl 0.3559`, `flip 11.11%`, `citation 0.2915`) → **❌ FAIL (exit `1`)**.
- **`facet matrix --layer-scan label=scan.json`** adds an inline SVG **VRAM vs. Mean KL Pareto frontier scatter plot** (`#pareto-svg`) and optional **Layer Sensitivity Heatmap** (`#layer-card`) with zero JS/runtime dependencies. [`all_formats_matrix.html`](results/v0.70/all_formats_matrix.html) aggregates **26 runs across `v0.30`–`v0.70`** (`INT8`, `NF4`, mixed-precision `--keep-fp16`, `GGUF Q8_0/Q5_K_M/Q4_K_M`, `llama-imatrix IQ4_XS`, and `KV-cache INT8/INT4`) alongside `EXAONE-2.4B`, `Qwen2.5-3B`, and `Qwen2.5-7B` projection sensitivity heatmaps.

---

## Real Results — `v0.8.0` (KIVI KV-Cache Recovery, `7B`/`7.8B` GGUF & Ollama/vLLM Backends)

Full reports & unified **38-run** cross-format dashboard (`v0.30`–`v0.80`): [`results/v0.80/`](results/v0.80/) ([`all_formats_matrix.md`](results/v0.80/all_formats_matrix.md), [`all_formats_matrix.html`](results/v0.80/all_formats_matrix.html)).

### 1. Resolving `Qwen2.5-3B` `INT4` KV-Cache Collapse (KIVI Per-Channel Key + Attention Sink)

Added causal `--kv-cache int4_sink|int4_kivi|int4_kivi_sink` modes in [`src/facet/runner_hf.py`](src/facet/runner_hf.py) (per-channel Key quantization in completed 32-token blocks, per-token Value quantization, optional 4 FP16 sink tokens — zero future leakage in teacher forcing).

| Model | Suite | Config | Mean KL | Δ vs `kv_int4` | p95 KL | Max KL | Top-1 Flip | Free-Gen Acc | Peak VRAM |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B` | `long_ctx` (18q) | `fp16+kv_int4` | 15.8555 | — | 16.1181 | 16.12 | 100.00% (107) | 0.0% | 9,094 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | `fp16+kv_int4_sink` | 16.1150 | `+1.6%` | 16.1181 | 16.12 | 100.00% (107) | 0.0% | 9,089 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | **`fp16+kv_int4_kivi`** | **0.0019** | **`-100.0%`** | **0.0051** | **0.09** | **0.00%** (0) | **100.0%** | 9,094 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | **`fp16+kv_int4_kivi_sink`** | **0.0020** | **`-100.0%`** | 0.0106 | **0.08** | **0.00%** (0) | **100.0%** | 9,094 MB |
| `Qwen2.5-3B` | `long_ctx` (18q) | **`nf4+kv_int4_kivi_sink`** | **0.0009** | **`-100.0%`** | **0.0056** | **0.04** | **0.00%** (0) | **100.0%** | **5,174 MB** (`-3,920 MB`) |
| `Qwen2.5-3B` | `60q v2` | `fp16+kv_int4` | 10.0005 | — | 16.1181 | 16.12 | 79.15% (1,382) | 3.3% | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | `fp16+kv_int4_sink` | 9.5547 | `-4.5%` | 16.1180 | 16.12 | 77.78% (1,358) | 0.0% | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | `fp16+kv_int4_kivi` | 0.1296 | `-98.7%` | 0.5224 | 15.19 | 5.50% (96) | **70.0%** | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | **`fp16+kv_int4_kivi_sink`** | **0.1023** | **`-99.0%`** | **0.4413** | 14.87 | **4.70%** (82) | 66.7% | 6,048 MB |
| `Qwen2.5-3B` | `60q v2` | `nf4+kv_int4_kivi_sink` | 0.3687 | `-96.3%` | 1.6919 | 16.03 | 12.08% (211) | 65.0% | **2,132 MB** (`-3,916 MB`) |
| `EXAONE-3.5-2.4B` | `60q v2` | `fp16+kv_int4` | 0.1202 | — | 0.6056 | 8.58 | 5.74% (101) | 61.7% | 4,698 MB |
| `EXAONE-3.5-2.4B` | `60q v2` | **`fp16+kv_int4_kivi_sink`** | **0.0196** | **`-83.7%`** | **0.0695** | **1.64** | **1.88%** (33) | **68.3%** | 4,698 MB |
| `EXAONE-3.5-2.4B` | `60q v2` | `nf4+kv_int4` | 0.2294 | `+90.8%` | 1.1240 | 13.89 | 7.56% (133) | 65.0% | 2,243 MB (`-2,455 MB`) |
| `EXAONE-3.5-2.4B` | `60q v2` | **`nf4+kv_int4_kivi_sink`** | **0.1184** | **`-1.5%`** | 0.6254 | 10.48 | 5.97% (105) | 65.0% | **2,243 MB** (`-2,455 MB`) |

> **Key finding:** Protecting attention sinks alone (`int4_sink`) fails completely on `Qwen2.5-3B` (`16.12` KL, `0.0%` Acc). Switching Keys to **per-channel quantization (KIVI, `group_size=32`)** eliminates the collapse: **`long_ctx` drops from `15.86 → 0.0019` KL (`0` flips, `100.0%` Acc)**, and **`60q v2` drops `-99.0%` (`10.00 → 0.1023` KL, `4.70%` flips)** — even outperforming `EXAONE-2.4B`'s naive `kv_int4` by **`6.1×`** (`0.1202 → 0.0196` KL). Full recovery reports: [`qwen-3b_longctx_kivi_recovery.md`](results/v0.80/qwen-3b_longctx_kivi_recovery.md), [`qwen-3b_v2_kivi_recovery.md`](results/v0.80/qwen-3b_v2_kivi_recovery.md), [`exaone-2-4b_v2_kivi_recovery.md`](results/v0.80/exaone-2-4b_v2_kivi_recovery.md).

### 2. `7B` / `7.8B` Real GGUF Benchmarks (`60q v2` · `-ngl 99`, `-c 2048`)

| Model | Source / Quant | Mean KL | p95 KL | Max KL | Top-1 Flip | Est. VRAM | Free-Gen Acc |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-7.8B-GGUF` | `Q8_0` (`LGAI-EXAONE`) | **0.0136** | **0.0023** | 14.30 | **0.48%** (8) | 8,021 MB | 70.0% → **70.0%** |
| `EXAONE-3.5-7.8B-GGUF` | `Q4_K_M` (`LGAI-EXAONE`) | **0.0917** | 0.2037 | 16.12 | **3.45%** (58) | **4,817 MB** | 70.0% → **73.3%** |
| `EXAONE-3.5-7.8B-GGUF` | `IQ4_XS` (`LGAI-EXAONE`) | 0.0986 | 0.2167 | 16.12 | 4.04% (68) | **4,441 MB** | 70.0% → 70.0% |
| `Qwen2.5-7B-GGUF` | `Q8_0` (`bartowski`*) | 0.1952 | 0.2420 | 16.12 | 4.33% (52) | 7,537 MB | 71.7% → 70.0% |
| `Qwen2.5-7B-GGUF` | `Q4_K_M` (`bartowski`*) | 0.2495 | 0.5019 | 16.12 | 6.91% (83) | **4,668 MB** | 71.7% → 70.0% |
| `Qwen2.5-7B-GGUF` | `IQ4_XS` (`bartowski`*) | 0.3238 | 0.7283 | 16.12 | 7.91% (95) | **4,138 MB** | 71.7% → 70.0% |

*(\*Caveat: `EXAONE-3.5-7.8B` baseline & quants all come from official `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF` (`BF16` Acc `70.0%`). `Qwen2.5-7B` uses official `Qwen/Qwen2.5-7B-Instruct-GGUF` `FP16` (`71.7%`) against `bartowski/Qwen2.5-7B-Instruct-GGUF` quants, so even `Q8_0` reflects minor cross-source conversion/rounding spikes (`HA03/HA08/HA10`). Both `7B`/`7.8B` baselines ran hybrid `-ngl 16 -c 2048` on 64 GB RAM; all quantized builds ran 100% GPU `-ngl 99`. Compared with `v0.30` `EXAONE-7.8B` `bitsandbytes NF4` (`7,018 MB`, `68.3%`), `GGUF Q4_K_M` saves **2.2 GB VRAM** while achieving **`73.3%` Acc**.)*

### 3. Live Local `Ollama` & `vLLM` Serving Verification

- **`--backend ollama`** tries `/v1/chat/completions` (`logprobs: true`) and falls back cleanly to native `/api/chat` when an Ollama build omits logprobs. Verified live on local `qwen2.5:7b` (`60q v2`, `32.8s`): **`41/60` (`68.3%`)**, **`60/60` logprobs** (`fallback=0`), **`42.1 tok/s`** ([`ollama_qwen2-5-7b_v2_score.md`](results/v0.80/ollama_qwen2-5-7b_v2_score.md)).
- **`--backend vllm`** supports free-gen `/v1/chat/completions` and exact tail-aligned `--teacher-forcing-from` via `/v1/completions` (`echo: true, max_tokens: 0`).

---

## Real Results — `v0.9.5` (Native `llama.cpp` KV-Cache, Official Same-Source `Qwen2.5-7B` & 3rd Architecture `Llama-3.2-3B`)

Full reports & unified **44-run** cross-format dashboard across **3 model families (`EXAONE-3.5`, `Qwen2.5`, `Llama-3.2`)**: [`results/v0.95/`](results/v0.95/) ([`all_formats_matrix.md`](results/v0.95/all_formats_matrix.md), [`all_formats_matrix.html`](results/v0.95/all_formats_matrix.html)).

### 1. Real Packed Native `llama.cpp` KV-Cache Quantization (`-fa on -c 8192`, `ko_longctx` 18q)

Confirms that our `v0.7.0` fake-quant finding holds on **real packed CUDA KV buffers** with actual VRAM savings:

| Model (`Q8_0` weights) | KV Type (`-ctk/-ctv`) | Mean KL | p95 KL | Max KL | Top-1 Flip | Free-Gen Acc | Server VRAM (Δ) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-GGUF` (`head_dim=128`) | `f16` | 0.0000 | 0.0000 | 0.00 | 0.00% (0) | **100.0%** | 3,682 MB |
| `Qwen2.5-3B-GGUF` (`head_dim=128`) | **`q8_0`** | **0.0010** | **0.0011** | **0.06** | 1.87% (2) | **100.0%** | **3,567 MB (`-115 MB`)** |
| `Qwen2.5-3B-GGUF` (`head_dim=128`) | **`q4_0`** | **3.3519** | **16.1181** | **16.12** | **32.71%** (35) | **38.9%** | **3,470 MB (`-212 MB`)** |

*(Compatibility note: `EXAONE-3.5-2.4B` has `head_dim=80`, which is rejected by `llama.cpp`'s `q8_0`/`q4_0` KV quantization because block size `32` does not divide `n_embd_head_k=80`.)*

### 2. Official Same-Source `Qwen/Qwen2.5-7B-Instruct-GGUF` (`60q v2`, Resolves `v0.8.0` Caveat)

| Source / Quant | Mean KL | p95 KL | Max KL | Top-1 Flip | Est. VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **`Q8_0`** (official `Qwen` vs official `FP16`) | **0.0271** | **0.0057** | 16.12 | **1.17%** (14) | **7,532 MB** | 71.7% → **71.7%** |
| **`Q4_K_M`** (official `Qwen` vs official `FP16`) | **0.1804** | 0.4134 | 16.12 | **5.00%** (60) | **4,615 MB** | 71.7% → 66.7% |

> **Impact:** Using identical official `Qwen` weights slashes `Q8_0` Mean KL by **`7.2×`** vs cross-source `bartowski` (`0.1952 → 0.0271`), and delivers **`2.0×` lower KL, `3.0×` fewer flips, and `1,386 MB` less VRAM** than `bitsandbytes LLM.int8()` (`0.0549` KL, `3.51%`, `8,918 MB`).

### 3. Third Model Architecture — `unsloth/Llama-3.2-3B-Instruct` (`60q v2` + `long_ctx` + Layer Scan)

*(Note: `kakaocorp/kanana-nano-2.1b-instruct` failed `transformers 5.27.1` strict config validation because `hidden_size=1792` is not divisible by `num_attention_heads=24`, so we evaluated the ungated Meta `Llama-3.2-3B-Instruct` architecture.)*

| Suite | Config | Mean KL | p95 KL | Max KL | Top-1 Flip | Free-Gen Acc | Peak VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `60q v2` | `int8` | **0.0479** | 0.1875 | 11.13 | 3.12% (45) | **65.0%** | 3,686 MB |
| `60q v2` | `nf4` | 0.1343 | 0.6583 | 9.94 | 6.25% (90) | 60.0% | **2,383 MB** |
| `60q v2` | `fp16+kv_int4` | 0.0980 | 0.4831 | 5.77 | 5.35% (77) | 63.3% | 6,298 MB |
| `60q v2` | **`fp16+kv_int4_kivi_sink`** | **0.0300** (`-69.4%`) | **0.1333** | 8.97 | **2.22%** (32) | 61.7% | 6,298 MB |
| `long_ctx` (18q) | `fp16+kv_int4` | 0.0312 | 0.2182 | 0.94 | 2.22% (2) | **100.0%** | 10,081 MB |
| `long_ctx` (18q) | **`fp16+kv_int4_kivi_sink`** | **0.0116** (`-62.8%`) | **0.0298** | **0.73** | **0.00%** (0) | **100.0%** | 10,080 MB |

- **Cross-architecture layer scan (`NF4`, 24q):** `Llama-3.2-3B` **`first_4` = `73.4%`** (`+0.0369` KL drop, `+579 MB`) > `middle` `25.1%` > `last_4` `1.5%` — matching `EXAONE-2.4B` (`66.3%`) and `Qwen2.5-3B` (`52.8%`)!
- **Cross-architecture KIVI win:** Per-channel Key quantization cuts `kv_int4` Mean KL across **all 3 architectures** (`EXAONE-3.5`: `-83.7%`, `Qwen2.5`: `-99.0%`, `Llama-3.2`: `-69.4%`).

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
# List built-in suites bundled inside the PyPI wheel (no git clone required!)
facet suites
facet validate ko_v2

# One-command end-to-end audit (compare + X-ray + auto-diagnose + CI gate + matrix)
facet audit --baseline sample_fp16 --candidate int4=sample_int4 --max-mean-kl 0.15 --out-dir out/audit

# Automated root-cause diagnosis & recovery prescription on any report
facet diagnose --from-report results/v0.70/qwen-3b_longctx_fp16_vs_kv_int4.html --out out/diagnose.md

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

# KV-cache quantization check on the 18-prompt Korean long-context needle suite
facet validate examples/ko_longctx_v1.jsonl
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts examples/ko_longctx_v1.jsonl --precision nf4 --kv-cache int4_kivi_sink --teacher-forcing-from runs/v0.70/qwen-3b_longctx_fp16.jsonl --out out/longctx_nf4_kivi_sink_tf.jsonl

# One-click Ollama & vLLM serving backends (zero runtime deps)
facet run-api --backend ollama --base-url http://127.0.0.1:11434 --model qwen2.5:7b --precision ollama_q4 --prompts examples/ko_diagnostic_v2.jsonl --out out/ollama.jsonl
facet run-api --backend vllm --base-url http://127.0.0.1:8000 --model Qwen/Qwen2.5-7B-Instruct-AWQ --precision awq4 --prompts examples/ko_diagnostic_v2.jsonl --teacher-forcing-from out/vllm_fp16.jsonl --out out/vllm_awq_tf.jsonl

# CI regression gate (returns exit code 0 on PASS, 1 on FAIL)
facet gate --from-report results/v0.60/exaone-2-4b-gguf_v2_bf16_vs_q8_0.html --max-mean-kl 0.05 --max-flip-rate 0.02 --max-axis-kl citation=0.05 --out out/gate.md

# Unified Matrix v2 dashboard with inline SVG Pareto frontier + layer sensitivity heatmap
facet matrix results/v0.70 --pattern "*_vs_*.html" --format html --layer-scan "EXAONE-2.4B=results/v0.50/exaone-2-4b_proj_scan.json" --layer-scan "Qwen2.5-3B=results/v0.50/qwen-3b_proj_scan.json" --layer-scan "Qwen2.5-7B=results/v0.50/qwen-7b_proj_scan.json" --out out/matrix_v2.html
```

### Reusable GitHub Action (`action.yml`)

```yaml
- uses: jsm0976/facet@v0.9.0
  with:
    report: reports/fp16_vs_q4.html
    max-mean-kl: "0.15"
    max-flip-rate: "0.05"
    max-axis-kl: "citation=0.20,json=0.10"
    post-comment: "true"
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
- [x] `v0.7.0`: KV-cache quantization diagnostics (`--kv-cache int8|int4` + 18q Korean `ko_longctx_v1.jsonl`), `facet gate` CI regression gate (PASS/FAIL exit codes), and unified Pareto/heatmap matrix dashboard v2 (`results/v0.70/`).
- [x] `v0.8.0`: Causal KIVI per-channel Key + attention sink KV-cache recovery (`int4_sink`/`int4_kivi`/`int4_kivi_sink`), `7B`/`7.8B` real GGUF benchmarks (`Q8_0`/`Q4_K_M`/`IQ4_XS`), and zero-dep `ollama`/`vllm` backends (`results/v0.80/`).
- [x] `v0.9.0`: Wheel-packaged built-in suites (`facet suites`, `src/facet/data/`), automated root-cause `facet diagnose`, one-command `facet audit`, reusable GitHub Action (`action.yml`), and modernized CI (`actions/checkout@v6`, `setup-python@v6`, Python `3.11–3.14`).
- [x] `v0.9.5`: Native packed `llama.cpp` KV-cache VRAM+KL benchmarks (`-ctk/-ctv q8_0/q4_0`), official same-source `Qwen2.5-7B-GGUF` verification (`7.2×` lower KL vs cross-source), and 3rd model family `Llama-3.2-3B-Instruct` sweep + layer scan + KIVI check (`results/v0.95/`).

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
