# facet Layer Sensitivity — Qwen/Qwen2.5-3B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM | KL / 100 MB |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `first_4:mlp` | 0.3464 | 0.3036 | **+0.0428** | 41.7% | +389 MB | 0.0110 |
| 2 | `last_4:mlp` | 0.3464 | 0.3212 | **+0.0252** | 24.6% | +401 MB | 0.0063 |
| 3 | `first_4:attn` | 0.3464 | 0.3216 | **+0.0248** | 24.2% | +62 MB | 0.0400 |
| 4 | `last_4:attn` | 0.3464 | 0.3366 | **+0.0098** | 9.5% | +62 MB | 0.0158 |
| 5 | `last_4:down_proj` | 0.3464 | 0.3531 | **-0.0067** | 0.0% | +139 MB | -0.0048 |
| 6 | `middle:down_proj` | 0.3464 | 0.3566 | **-0.0102** | 0.0% | +137 MB | -0.0075 |
| 7 | `first_4:down_proj` | 0.3464 | 0.3573 | **-0.0109** | 0.0% | +136 MB | -0.0080 |
| 8 | `first_4:o_proj` | 0.3464 | 0.3638 | **-0.0174** | 0.0% | +35 MB | -0.0502 |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
