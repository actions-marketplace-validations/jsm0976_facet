# facet compare: `bf16` → `iq4_xs_en` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0491` / `0.2558` / `2.7462` nats
- **Top-1 Flip Rate:** `3.47%` (`61/1760`)
- **Throughput:** `64.75` → `79.66` tok/s (`1.23x`) · **VRAM:** `5142.0` → `1823.0` MB (`-64.5%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0977 | 2.7462 | 6.43% | 50.0% | - |
| arithmetic | 10 | 0.0912 | 0.9936 | 3.62% | 10.0% | - |
| long_ctx | 10 | 0.0638 | 1.9121 | 4.14% | 90.0% | - |
| citation | 10 | 0.0350 | 0.6841 | 1.53% | 100.0% | - |
| refusal | 10 | 0.0313 | 0.3664 | 0.00% | 100.0% | - |
| json | 10 | 0.0058 | 0.2728 | 0.32% | 80.0% | - |
