# facet compare: `fp16` → `nf4_kv_int4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.2294` / `1.1240` / `13.8858` nats
- **Top-1 Flip Rate:** `7.56%` (`133/1760`)
- **Throughput:** `20.26` → `150.24` tok/s (`7.41x`) · **VRAM:** `4660.6` → `2243.1` MB (`-51.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 2.1119 | 13.8858 | 33.33% | 100.0% | - |
| grammar | 10 | 0.3793 | 8.1094 | 14.62% | 50.0% | - |
| arithmetic | 10 | 0.3734 | 8.3733 | 5.52% | 10.0% | - |
| citation | 10 | 0.3228 | 6.2787 | 6.11% | 100.0% | - |
| long_ctx | 10 | 0.2638 | 6.3558 | 8.56% | 90.0% | - |
| json | 10 | 0.0165 | 1.3209 | 0.63% | 80.0% | - |
