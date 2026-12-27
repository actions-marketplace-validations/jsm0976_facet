# facet compare: `fp16` → `nf4+first4-last4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.2926` / `1.4566` / `15.9524` nats
- **Top-1 Flip Rate:** `9.97%` (`174/1746`)
- **Throughput:** `17.5` → `290.3` tok/s (`16.59x`) · **VRAM:** `5992.6` → `3096.0` MB (`-48.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.5785 | 10.0783 | 16.32% | 20.0% | - |
| refusal | 10 | 0.5758 | 15.9524 | 17.52% | 100.0% | - |
| long_ctx | 10 | 0.3485 | 14.9421 | 10.92% | 90.0% | - |
| arithmetic | 10 | 0.3146 | 7.5552 | 8.59% | 10.0% | - |
| citation | 10 | 0.1729 | 5.8947 | 6.00% | 100.0% | - |
| json | 10 | 0.1281 | 10.1113 | 3.64% | 60.0% | - |
