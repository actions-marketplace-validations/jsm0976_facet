# facet Layer Sensitivity — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (NF4)

| Rank | Layer Group (kept FP16) | Base KL | Restored KL | KL Drop | Share | Extra Weight VRAM | KL / 100 MB |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `first_4:mlp` | 0.0621 | 0.0497 | **+0.0124** | 34.1% | +739 MB | 0.0017 |
| 2 | `first_4:down_proj` | 0.0621 | 0.0516 | **+0.0105** | 28.8% | +251 MB | 0.0042 |
| 3 | `middle:down_proj` | 0.0621 | 0.0556 | **+0.0065** | 18.0% | +251 MB | 0.0026 |
| 4 | `last_4:down_proj` | 0.0621 | 0.0596 | **+0.0025** | 6.9% | +253 MB | 0.0010 |
| 5 | `first_4:o_proj` | 0.0621 | 0.0597 | **+0.0024** | 6.5% | +96 MB | 0.0025 |
| 6 | `first_4:attn` | 0.0621 | 0.0601 | **+0.0020** | 5.4% | +226 MB | 0.0009 |
| 7 | `last_4:attn` | 0.0621 | 0.0620 | **+0.0001** | 0.3% | +226 MB | 0.0000 |
| 8 | `last_4:mlp` | 0.0621 | 0.0624 | **-0.0003** | 0.0% | +740 MB | -0.0000 |

> Note: `embed` and `lm_head` are kept in FP16 by default in `bitsandbytes`, so their delta is `0.0000` / `+0 MB`.
