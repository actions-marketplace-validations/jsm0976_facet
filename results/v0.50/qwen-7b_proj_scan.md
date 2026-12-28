# facet Layer Sensitivity — Qwen/Qwen2.5-7B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM | KL / 100 MB |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `last_4:mlp` | 0.1613 | 0.1233 | **+0.0380** | 25.1% | +1163 MB | 0.0033 |
| 2 | `first_4:mlp` | 0.1613 | 0.1285 | **+0.0328** | 21.7% | +1170 MB | 0.0028 |
| 3 | `last_4:down_proj` | 0.1613 | 0.1346 | **+0.0266** | 17.6% | +392 MB | 0.0068 |
| 4 | `last_4:attn` | 0.1613 | 0.1462 | **+0.0151** | 10.0% | +176 MB | 0.0086 |
| 5 | `first_4:o_proj` | 0.1613 | 0.1474 | **+0.0138** | 9.2% | +81 MB | 0.0171 |
| 6 | `first_4:down_proj` | 0.1613 | 0.1488 | **+0.0125** | 8.3% | +396 MB | 0.0032 |
| 7 | `first_4:attn` | 0.1613 | 0.1490 | **+0.0123** | 8.1% | +181 MB | 0.0068 |
| 8 | `middle:down_proj` | 0.1613 | 0.1650 | **-0.0037** | 0.0% | +395 MB | -0.0009 |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
