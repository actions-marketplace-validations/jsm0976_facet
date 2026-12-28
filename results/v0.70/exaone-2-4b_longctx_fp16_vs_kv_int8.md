# facet compare: `fp16` → `kv_int8` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `0.0000` / `0.0002` / `0.0012` nats
- **Top-1 Flip Rate:** `0.00%` (`0/107`)
- **Throughput:** `5.87` → `8.19` tok/s (`1.4x`) · **VRAM:** `7753.3` → `7757.4` MB (`--0.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0000 | 0.0012 | 0.00% | 100.0% | - |
