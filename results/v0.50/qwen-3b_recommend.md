# facet Recommend — Qwen2.5-3B (500 MB Budget)

- **VRAM Budget:** `500 MB` (max `3` non-overlapping groups)
- **Recommended `--keep-fp16`:** `first_4:mlp,first_4:attn`
- **Estimated KL Drop (additive):** **`+0.0676`** · **Est. Extra VRAM:** `+451 MB`
- **`llama.cpp` override hint:** `blk\.(0|1|2|3)\.ffn_.*\.weight=F16 , blk\.(0|1|2|3)\.attn_.*\.weight=F16`

```bash
facet run-hf --model <MODEL_ID> --prompts examples/ko_diagnostic_v2.jsonl --precision nf4 --keep-fp16 first_4:mlp,first_4:attn --out out/mixed.jsonl
```

## Efficiency Ranking (KL Drop per 100 MB VRAM)

| Rank | Group | KL Drop | Extra VRAM | KL Drop / 100 MB | Selected |
| ---: | --- | ---: | ---: | ---: | :---: |
| 1 | `first_4:attn` | **+0.0248** | +62 MB | 0.0400 | ✅ |
| 2 | `last_4:attn` | **+0.0098** | +62 MB | 0.0158 |  |
| 3 | `first_4:mlp` | **+0.0428** | +389 MB | 0.0110 | ✅ |
| 4 | `last_4:mlp` | **+0.0252** | +401 MB | 0.0063 |  |

> Note: Combined KL drop is an **additive estimate** from independent single-group scans; verify end-to-end with `facet run-hf --keep-fp16` + `facet recovery`.
