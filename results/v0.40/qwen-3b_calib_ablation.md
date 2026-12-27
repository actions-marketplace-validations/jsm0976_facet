# facet Calibration Ablation — `Qwen/Qwen2.5-3B-Instruct`

> Method: Pure-PyTorch simulated **group-128 asymmetric INT4** PTQ with AWQ-style activation-aware per-channel scaling (`alpha=0.5`).
> Evaluated via exact `token_id`-aligned teacher forcing on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts) using matched zero-leakage calibration sets (`calib_en_128.jsonl` vs `calib_ko_128.jsonl`).

## Overall

| Variant | Calibration | Tokens | Mean KL | Δ vs RTN4 | p95 KL | Max KL | Top-1 Flip | Δ Flip |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `rtn4` | none (uncalibrated) | 1,746 | **0.6130** | — | 3.0590 | 16.10 | 15.69% (274) | — |
| `awq-en-128` | EN (128 passages) | 1,746 | **0.3858** | -37.1% | 1.7995 | 15.51 | 10.54% (184) | -5.15 pp |
| `awq-ko-128` | KO (128 passages) | 1,746 | **0.4451** | -27.4% | 2.0807 | 16.10 | 12.54% (219) | -3.15 pp |

## Mean KL by Korean Axis (nats)

| Axis | `rtn4` | `awq-en-128` | `awq-ko-128` |
| --- | ---: | ---: | ---: |
| `arithmetic` | 0.8640 | 0.6437 | 1.0579 |
| `citation` | 0.9566 | 0.5729 | 0.7172 |
| `grammar` | 0.8405 | 2.0507 | 1.4347 |
| `json` | 0.2559 | 0.2123 | 0.1138 |
| `long_ctx` | 0.6771 | 0.3197 | 0.3544 |
| `refusal` | 0.7392 | 0.4633 | 0.6362 |
