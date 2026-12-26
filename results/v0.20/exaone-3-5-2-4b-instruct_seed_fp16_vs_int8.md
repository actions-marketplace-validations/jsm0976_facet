# facet compare: `fp16` → `int8` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 12 · **Aligned tokens:** 404
- **Mean / p95 / Max KL:** `0.0151` / `0.0348` / `1.0047` nats
- **Top-1 Flip Rate:** `0.74%` (`3/404`)
- **Throughput:** `19.04` → `133.48` tok/s (`7.01x`) · **VRAM:** `4627.7` → `3223.3` MB (`-30.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 2 | 0.0642 | 0.6474 | 0.00% | 100.0% | - |
| arithmetic | 2 | 0.0375 | 1.0047 | 2.47% | 100.0% | - |
| long_ctx | 2 | 0.0167 | 0.6224 | 0.00% | 100.0% | - |
| grammar | 2 | 0.0080 | 0.2439 | 1.41% | 0.0% | - |
| json | 2 | 0.0070 | 0.5300 | 0.00% | 100.0% | - |
| refusal | 2 | 0.0032 | 0.0103 | 0.00% | 100.0% | - |
