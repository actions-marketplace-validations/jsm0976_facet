# facet compare: `fp16` → `nf4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.3559` / `1.7169` / `16.1180` nats
- **Top-1 Flip Rate:** `11.11%` (`194/1746`)
- **Throughput:** `17.5` → `267.15` tok/s (`15.27x`) · **VRAM:** `5992.6` → `2225.6` MB (`-62.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.8576 | 15.9610 | 18.25% | 100.0% | - |
| grammar | 10 | 0.5651 | 12.7315 | 13.68% | 20.0% | - |
| arithmetic | 10 | 0.4829 | 13.0160 | 9.91% | 10.0% | - |
| long_ctx | 10 | 0.3435 | 15.0905 | 12.32% | 90.0% | - |
| citation | 10 | 0.2915 | 16.1180 | 8.00% | 100.0% | - |
| json | 10 | 0.1855 | 11.4075 | 6.48% | 60.0% | - |
