# facet compare: `bf16` → `iq4_xs_ko` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0559` / `0.2646` / `9.7288` nats
- **Top-1 Flip Rate:** `3.92%` (`69/1760`)
- **Throughput:** `64.75` → `81.11` tok/s (`1.25x`) · **VRAM:** `5142.0` → `1835.0` MB (`-64.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.1320 | 2.7947 | 7.31% | 50.0% | - |
| arithmetic | 10 | 0.0975 | 9.7288 | 3.62% | 10.0% | - |
| long_ctx | 10 | 0.0541 | 1.6981 | 4.14% | 90.0% | - |
| citation | 10 | 0.0356 | 0.3797 | 3.05% | 100.0% | - |
| refusal | 10 | 0.0169 | 0.1476 | 0.00% | 100.0% | - |
| json | 10 | 0.0056 | 0.1792 | 1.27% | 80.0% | - |
