# facet compare: `fp16` → `int8` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 180 · **Aligned tokens:** 3229
- **Mean / p95 / Max KL:** `0.0234` / `0.0855` / `2.3527` nats
- **Top-1 Flip Rate:** `2.38%` (`77/3229`)
- **Throughput:** `22.14` → `77.75` tok/s (`3.51x`) · **VRAM:** `4643.7` → `3266.5` MB (`-29.7%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 30 | 0.0917 | 2.3023 | 9.93% | 36.7% | - |
| grammar | 30 | 0.0442 | 2.3527 | 3.51% | 43.3% | - |
| long_ctx | 30 | 0.0254 | 1.3339 | 3.27% | 96.7% | - |
| citation | 30 | 0.0145 | 0.7817 | 1.98% | 96.7% | - |
| refusal | 30 | 0.0040 | 0.0963 | 0.00% | 100.0% | - |
| json | 30 | 0.0007 | 0.1456 | 0.12% | 93.3% | - |
