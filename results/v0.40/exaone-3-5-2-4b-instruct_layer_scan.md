# facet Layer Sensitivity — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `first_4` | 0.0621 | 0.0457 | **+0.0164** | 66.3% | +958 MB |
| 2 | `middle` | 0.0621 | 0.0542 | **+0.0079** | 31.9% | +957 MB |
| 3 | `last_4` | 0.0621 | 0.0616 | **+0.0005** | 1.8% | +958 MB |
| 4 | `embed` | 0.0621 | 0.0621 | **+0.0000** | 0.0% | +9 MB |
| 5 | `lm_head` | 0.0621 | 0.0621 | **+0.0000** | 0.0% | +9 MB |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
