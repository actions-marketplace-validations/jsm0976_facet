# facet Layer Sensitivity — Qwen/Qwen2.5-3B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `first_4` | 0.3464 | 0.2685 | **+0.0779** | 52.8% | +441 MB |
| 2 | `last_4` | 0.3464 | 0.3024 | **+0.0441** | 29.9% | +454 MB |
| 3 | `middle` | 0.3464 | 0.3209 | **+0.0255** | 17.3% | +442 MB |
| 4 | `embed` | 0.3464 | 0.3464 | **+0.0000** | 0.0% | +9 MB |
| 5 | `lm_head` | 0.3464 | 0.3464 | **+0.0000** | 0.0% | +9 MB |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
