# facet Calibration Ablation — `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct`

> Method: Pure-PyTorch simulated **group-128 asymmetric INT4** PTQ with AWQ-style activation-aware per-channel scaling (per-layer MSE grid search over `alpha in [0.0, 0.2, 0.4, 0.6, 0.8]`).
> Evaluated via exact `token_id`-aligned teacher forcing on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts) using matched zero-leakage calibration sets (`calib_en_128.jsonl`, `calib_ko_128.jsonl`, `calib_ko_en_128.jsonl`).

## Overall

| Variant | Calibration | Mean α* | Tokens | Mean KL | Δ vs RTN4 | p95 KL | Max KL | Top-1 Flip | Δ Flip |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `rtn4` | none (uncalibrated) | — | 1,760 | **0.1755** | — | 0.8769 | 13.07 | 6.82% (120) | — |
| `awq-en-128` | EN (128 passages) | 0.38 | 1,760 | **0.1211** | -31.0% | 0.5554 | 6.70 | 5.97% (105) | -0.85 pp |
| `awq-ko-128` | KO (128 passages) | 0.38 | 1,760 | **0.1053** | -40.0% | 0.6227 | 5.81 | 5.62% (99) | -1.19 pp |
| `awq-ko-en-128` | KO+EN (128 passages) | 0.38 | 1,760 | **0.1028** | -41.4% | 0.5137 | 6.28 | 5.23% (92) | -1.59 pp |

## Mean KL by Korean Axis (nats)

| Axis | `rtn4` | `awq-en-128` | `awq-ko-128` | `awq-ko-en-128` |
| --- | ---: | ---: | ---: | ---: |
| `arithmetic` | 0.3329 | 0.2364 | 0.2209 | 0.2829 |
| `citation` | 0.1250 | 0.0876 | 0.1699 | 0.1031 |
| `grammar` | 0.3839 | 0.2137 | 0.2171 | 0.1955 |
| `json` | 0.1055 | 0.0112 | 0.0080 | 0.0187 |
| `long_ctx` | 0.1668 | 0.1956 | 0.1300 | 0.1430 |
| `refusal` | 0.0750 | 0.0307 | 0.0194 | 0.0384 |
