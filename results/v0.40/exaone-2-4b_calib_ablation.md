# facet Calibration Ablation — `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct`

> Method: Pure-PyTorch simulated **group-128 asymmetric INT4** PTQ with AWQ-style activation-aware per-channel scaling (`alpha=0.5`).
> Evaluated via exact `token_id`-aligned teacher forcing on `examples/ko_diagnostic_v2.jsonl` (60 hard Korean prompts) using matched zero-leakage calibration sets (`calib_en_128.jsonl` vs `calib_ko_128.jsonl`).

## Overall

| Variant | Calibration | Tokens | Mean KL | Δ vs RTN4 | p95 KL | Max KL | Top-1 Flip | Δ Flip |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `rtn4` | none (uncalibrated) | 1,760 | **0.1755** | — | 0.8769 | 13.07 | 6.82% (120) | — |
| `awq-en-128` | EN (128 passages) | 1,760 | **0.1235** | -29.6% | 0.6024 | 15.44 | 5.23% (92) | -1.59 pp |
| `awq-ko-128` | KO (128 passages) | 1,760 | **0.0960** | -45.3% | 0.4587 | 4.79 | 4.83% (85) | -1.99 pp |

## Mean KL by Korean Axis (nats)

| Axis | `rtn4` | `awq-en-128` | `awq-ko-128` |
| --- | ---: | ---: | ---: |
| `arithmetic` | 0.3329 | 0.1781 | 0.1834 |
| `citation` | 0.1250 | 0.1681 | 0.1586 |
| `grammar` | 0.3839 | 0.1965 | 0.1813 |
| `json` | 0.1055 | 0.0144 | 0.0140 |
| `long_ctx` | 0.1668 | 0.2205 | 0.1352 |
| `refusal` | 0.0750 | 0.0279 | 0.1002 |
