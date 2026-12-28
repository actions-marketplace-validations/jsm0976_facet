# facet Recommend — EXAONE-3.5-2.4B (500 MB Budget)

- **VRAM Budget:** `500 MB` (max `3` non-overlapping groups)
- **Recommended `--keep-fp16`:** `first_4:down_proj,first_4:o_proj`
- **Estimated KL Drop (additive):** **`+0.0128`** · **Est. Extra VRAM:** `+347 MB`
- **`llama.cpp` override hint:** `blk\.(0|1|2|3)\.ffn_down\.weight=F16 , blk\.(0|1|2|3)\.attn_output\.weight=F16`

```bash
facet run-hf --model <MODEL_ID> --prompts examples/ko_diagnostic_v2.jsonl --precision nf4 --keep-fp16 first_4:down_proj,first_4:o_proj --out out/mixed.jsonl
```

## Efficiency Ranking (KL Drop per 100 MB VRAM)

| Rank | Group | KL Drop | Extra VRAM | KL Drop / 100 MB | Selected |
| ---: | --- | ---: | ---: | ---: | :---: |
| 1 | `first_4:down_proj` | **+0.0105** | +251 MB | 0.0042 | ✅ |
| 2 | `middle:down_proj` | **+0.0065** | +251 MB | 0.0026 |  |
| 3 | `first_4:o_proj` | **+0.0024** | +96 MB | 0.0025 | ✅ |
| 4 | `first_4:mlp` | **+0.0124** | +739 MB | 0.0017 |  |
| 5 | `last_4:down_proj` | **+0.0025** | +253 MB | 0.0010 |  |
| 6 | `first_4:attn` | **+0.0020** | +226 MB | 0.0009 |  |
| 7 | `last_4:attn` | **+0.0001** | +226 MB | 0.0000 |  |

> Note: Combined KL drop is an **additive estimate** from independent single-group scans; verify end-to-end with `facet run-hf --keep-fp16` + `facet recovery`.
