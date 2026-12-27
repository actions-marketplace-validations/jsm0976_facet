# facet compare: `bf16` → `int8` (Qwen/Qwen2.5-7B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1225
- **Mean / p95 / Max KL:** `0.0549` / `0.1239` / `16.1181` nats
- **Top-1 Flip Rate:** `3.51%` (`43/1225`)
- **Throughput:** `1.61` → `84.09` tok/s (`52.14x`) · **VRAM:** `9754.7` → `8917.5` MB (`-8.6%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.3319 | 10.2290 | 6.00% | 100.0% | - |
| arithmetic | 10 | 0.0687 | 16.1181 | 4.57% | 20.0% | - |
| citation | 10 | 0.0671 | 1.5379 | 5.33% | 60.0% | - |
| grammar | 10 | 0.0354 | 0.8804 | 3.95% | 40.0% | - |
| long_ctx | 10 | 0.0094 | 0.3940 | 0.00% | 100.0% | - |
| json | 10 | 0.0091 | 0.3601 | 2.40% | 90.0% | - |
