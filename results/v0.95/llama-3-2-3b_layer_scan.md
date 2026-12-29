# facet Layer Sensitivity — unsloth/Llama-3.2-3B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM | KL / 100 MB |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `first_4` | 0.1289 | 0.0920 | **+0.0369** | 73.4% | +579 MB | 0.0064 |
| 2 | `middle` | 0.1289 | 0.1163 | **+0.0126** | 25.1% | +579 MB | 0.0022 |
| 3 | `last_4` | 0.1289 | 0.1281 | **+0.0008** | 1.5% | +579 MB | 0.0001 |
| 4 | `embed` | 0.1289 | 0.1289 | **+0.0000** | 0.0% | +9 MB | 0.0000 |
| 5 | `lm_head` | 0.1289 | 0.1289 | **+0.0000** | 0.0% | +9 MB | 0.0000 |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
