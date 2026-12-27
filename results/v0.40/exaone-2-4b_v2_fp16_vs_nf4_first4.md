# facet compare: `fp16` → `nf4+first4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0776` / `0.4571` / `4.3285` nats
- **Top-1 Flip Rate:** `5.23%` (`92/1760`)
- **Throughput:** `20.26` → `250.16` tok/s (`12.34x`) · **VRAM:** `4660.6` → `3271.7` MB (`-29.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.4800 | 2.1381 | 26.67% | 100.0% | - |
| grammar | 10 | 0.1514 | 4.3285 | 11.11% | 50.0% | - |
| arithmetic | 10 | 0.0950 | 2.5920 | 3.28% | 10.0% | - |
| long_ctx | 10 | 0.0900 | 2.4972 | 6.35% | 90.0% | - |
| citation | 10 | 0.0678 | 1.7767 | 3.05% | 100.0% | - |
| json | 10 | 0.0038 | 0.2275 | 0.00% | 80.0% | - |
