# facet Recommend — Qwen2.5-7B (800 MB Budget)

- **VRAM Budget:** `800 MB` (max `3` non-overlapping groups)
- **Recommended `--keep-fp16`:** `last_4:down_proj,last_4:attn,first_4:o_proj`
- **Estimated KL Drop (additive):** **`+0.0556`** · **Est. Extra VRAM:** `+650 MB`
- **`llama.cpp` override hint:** `blk\.(24|25|26|27)\.ffn_down\.weight=F16 , blk\.(24|25|26|27)\.attn_.*\.weight=F16 , blk\.(0|1|2|3)\.attn_output\.weight=F16`

```bash
facet run-hf --model <MODEL_ID> --prompts examples/ko_diagnostic_v2.jsonl --precision nf4 --keep-fp16 last_4:down_proj,last_4:attn,first_4:o_proj --out out/mixed.jsonl
```

## Efficiency Ranking (KL Drop per 100 MB VRAM)

| Rank | Group | KL Drop | Extra VRAM | KL Drop / 100 MB | Selected |
| ---: | --- | ---: | ---: | ---: | :---: |
| 1 | `first_4:o_proj` | **+0.0138** | +81 MB | 0.0171 | ✅ |
| 2 | `last_4:attn` | **+0.0151** | +176 MB | 0.0086 | ✅ |
| 3 | `last_4:down_proj` | **+0.0266** | +392 MB | 0.0068 | ✅ |
| 4 | `first_4:attn` | **+0.0123** | +181 MB | 0.0068 |  |
| 5 | `last_4:mlp` | **+0.0380** | +1163 MB | 0.0033 |  |
| 6 | `first_4:down_proj` | **+0.0125** | +396 MB | 0.0032 |  |
| 7 | `first_4:mlp` | **+0.0328** | +1170 MB | 0.0028 |  |

> Note: Combined KL drop is an **additive estimate** from independent single-group scans; verify end-to-end with `facet run-hf --keep-fp16` + `facet recovery`.
