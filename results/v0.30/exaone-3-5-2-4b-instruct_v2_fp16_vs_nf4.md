# facet compare: `fp16` → `nf4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.1023` / `0.5702` / `9.4663` nats
- **Top-1 Flip Rate:** `5.74%` (`101/1760`)
- **Throughput:** `20.26` → `291.39` tok/s (`14.38x`) · **VRAM:** `4660.6` → `2322.4` MB (`-50.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.4395 | 1.9876 | 26.67% | 100.0% | - |
| grammar | 10 | 0.2229 | 9.4663 | 12.28% | 50.0% | - |
| arithmetic | 10 | 0.1550 | 2.5977 | 4.31% | 10.0% | - |
| long_ctx | 10 | 0.1088 | 1.8620 | 5.52% | 90.0% | - |
| citation | 10 | 0.1028 | 3.0514 | 3.82% | 100.0% | - |
| json | 10 | 0.0111 | 1.2280 | 0.32% | 80.0% | - |
