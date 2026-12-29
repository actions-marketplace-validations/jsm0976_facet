# facet compare: `fp16` → `int8` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1440
- **Mean / p95 / Max KL:** `0.0479` / `0.1875` / `11.1335` nats
- **Top-1 Flip Rate:** `3.12%` (`45/1440`)
- **Throughput:** `20.89` → `95.24` tok/s (`4.56x`) · **VRAM:** `6251.6` → `3686.4` MB (`-41.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.7483 | 11.1335 | 4.08% | 80.0% | - |
| arithmetic | 10 | 0.1560 | 2.6592 | 3.31% | 40.0% | - |
| refusal | 10 | 0.1004 | 3.2479 | 6.00% | 100.0% | - |
| grammar | 10 | 0.0690 | 2.9410 | 6.31% | 10.0% | - |
| long_ctx | 10 | 0.0401 | 1.2410 | 2.27% | 90.0% | - |
| json | 10 | 0.0154 | 1.2404 | 1.35% | 80.0% | - |
