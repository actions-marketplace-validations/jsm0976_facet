# facet compare: `fp16` → `nf4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 180 · **Aligned tokens:** 3229
- **Mean / p95 / Max KL:** `0.1526` / `0.6961` / `13.9692` nats
- **Top-1 Flip Rate:** `6.26%` (`202/3229`)
- **Throughput:** `22.14` → `194.92` tok/s (`8.8x`) · **VRAM:** `4643.7` → `2260.6` MB (`-51.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 30 | 0.5102 | 13.9692 | 8.14% | 96.7% | - |
| arithmetic | 30 | 0.4513 | 6.6908 | 18.54% | 36.7% | - |
| long_ctx | 30 | 0.2202 | 10.0160 | 8.50% | 96.7% | - |
| grammar | 30 | 0.1969 | 9.8054 | 6.26% | 43.3% | - |
| refusal | 30 | 0.0817 | 1.3021 | 4.44% | 100.0% | - |
| json | 30 | 0.0052 | 1.5724 | 0.37% | 93.3% | - |
