# facet compare: `fp16` → `nf4_kv_int4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `0.0095` / `0.0500` / `0.2195` nats
- **Top-1 Flip Rate:** `0.00%` (`0/107`)
- **Throughput:** `5.87` → `7.56` tok/s (`1.29x`) · **VRAM:** `7753.3` → `5688.1` MB (`-26.6%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0098 | 0.2195 | 0.00% | 100.0% | - |
