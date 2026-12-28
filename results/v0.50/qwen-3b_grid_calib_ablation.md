# facet Calibration Ablation — `Qwen/Qwen2.5-3B-Instruct`

> Method: Pure-PyTorch simulated **group-128 asymmetric INT4** PTQ with AWQ-style activation-aware per-channel scaling (per-layer MSE grid search over `alpha in [0.0, 0.2, 0.4, 0.6, 0.8]`).
> Evaluated via exact `token_id`-aligned teacher forcing on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts) using matched zero-leakage calibration sets (`calib_en_128.jsonl`, `calib_ko_128.jsonl`, `calib_ko_en_128.jsonl`).

## Overall

| Variant | Calibration | Mean α* | Tokens | Mean KL | Δ vs RTN4 | p95 KL | Max KL | Top-1 Flip | Δ Flip |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `rtn4` | none (uncalibrated) | — | 1,746 | **0.6130** | — | 3.0590 | 16.10 | 15.69% (274) | — |
| `awq-en-128` | EN (128 passages) | 0.46 | 1,746 | **0.4452** | -27.4% | 2.1148 | 15.98 | 12.31% (215) | -3.38 pp |
| `awq-ko-128` | KO (128 passages) | 0.44 | 1,746 | **0.3579** | -41.6% | 1.7982 | 16.12 | 12.03% (210) | -3.67 pp |
| `awq-ko-en-128` | KO+EN (128 passages) | 0.47 | 1,746 | **0.3995** | -34.8% | 1.7180 | 16.12 | 11.34% (198) | -4.35 pp |

## Mean KL by Korean Axis (nats)

| Axis | `rtn4` | `awq-en-128` | `awq-ko-128` | `awq-ko-en-128` |
| --- | ---: | ---: | ---: | ---: |
| `arithmetic` | 0.8640 | 0.5454 | 0.6537 | 0.9479 |
| `citation` | 0.9566 | 0.3857 | 0.3554 | 0.4959 |
| `grammar` | 0.8405 | 1.8067 | 2.2806 | 0.8436 |
| `json` | 0.2559 | 0.2836 | 0.0836 | 0.1652 |
| `long_ctx` | 0.6771 | 0.3567 | 0.3250 | 0.3019 |
| `refusal` | 0.7392 | 0.5540 | 0.3703 | 0.6682 |
