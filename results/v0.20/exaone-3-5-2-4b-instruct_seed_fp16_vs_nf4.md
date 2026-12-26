# facet compare: `fp16` → `nf4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 12 · **Aligned tokens:** 404
- **Mean / p95 / Max KL:** `0.1138` / `0.4755` / `9.8886` nats
- **Top-1 Flip Rate:** `6.19%` (`25/404`)
- **Throughput:** `19.04` → `159.35` tok/s (`8.37x`) · **VRAM:** `4627.7` → `2217.6` MB (`-52.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 2 | 1.0732 | 9.8886 | 10.14% | 100.0% | - |
| arithmetic | 2 | 0.1470 | 3.6725 | 3.70% | 100.0% | - |
| grammar | 2 | 0.0842 | 1.3483 | 9.86% | 0.0% | - |
| refusal | 2 | 0.0776 | 0.2339 | 16.67% | 100.0% | - |
| json | 2 | 0.0515 | 2.5463 | 3.33% | 100.0% | - |
| long_ctx | 2 | 0.0388 | 1.0339 | 4.60% | 100.0% | - |
