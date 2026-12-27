# facet Layer Sensitivity — Qwen/Qwen2.5-7B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `last_4` | 0.1613 | 0.1282 | **+0.0331** | 49.6% | +1330 MB |
| 2 | `first_4` | 0.1613 | 0.1427 | **+0.0185** | 27.8% | +1337 MB |
| 3 | `middle` | 0.1613 | 0.1463 | **+0.0150** | 22.5% | +1338 MB |
| 4 | `embed` | 0.1613 | 0.1613 | **+0.0000** | 0.0% | +7 MB |
| 5 | `lm_head` | 0.1613 | 0.1613 | **+0.0000** | 0.0% | +7 MB |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
