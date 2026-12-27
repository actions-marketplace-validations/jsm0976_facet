# facet compare: `fp16` → `int8` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.1801` / `0.7917` / `16.1166` nats
- **Top-1 Flip Rate:** `6.36%` (`111/1746`)
- **Throughput:** `17.5` → `101.91` tok/s (`5.82x`) · **VRAM:** `5992.6` → `3566.2` MB (`-40.5%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.5123 | 14.4355 | 12.63% | 20.0% | - |
| refusal | 10 | 0.2374 | 15.9953 | 6.57% | 100.0% | - |
| arithmetic | 10 | 0.2310 | 16.1166 | 6.17% | 10.0% | - |
| long_ctx | 10 | 0.1872 | 15.2489 | 6.16% | 90.0% | - |
| citation | 10 | 0.1384 | 4.3545 | 5.33% | 100.0% | - |
| json | 10 | 0.0731 | 6.3033 | 2.83% | 60.0% | - |
