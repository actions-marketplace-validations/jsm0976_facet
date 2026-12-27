# facet compare: `fp16` → `int8` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0168` / `0.0581` / `0.9172` nats
- **Top-1 Flip Rate:** `1.76%` (`31/1760`)
- **Throughput:** `20.26` → `106.25` tok/s (`5.24x`) · **VRAM:** `4660.6` → `3328.6` MB (`-28.6%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0371 | 0.9172 | 3.51% | 50.0% | - |
| citation | 10 | 0.0213 | 0.3831 | 1.53% | 100.0% | - |
| long_ctx | 10 | 0.0174 | 0.8439 | 2.49% | 90.0% | - |
| arithmetic | 10 | 0.0172 | 0.4935 | 1.38% | 10.0% | - |
| refusal | 10 | 0.0049 | 0.0395 | 0.00% | 100.0% | - |
| json | 10 | 0.0018 | 0.0703 | 0.00% | 80.0% | - |
