# facet compare: `fp16` → `nf4_kv_int4_kivi_sink` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.1184` / `0.6254` / `10.4825` nats
- **Top-1 Flip Rate:** `5.97%` (`105/1760`)
- **Throughput:** `20.26` → `160.65` tok/s (`7.93x`) · **VRAM:** `4660.6` → `2243.1` MB (`-51.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.5490 | 2.2857 | 26.67% | 100.0% | - |
| grammar | 10 | 0.2644 | 9.4808 | 12.87% | 50.0% | - |
| arithmetic | 10 | 0.2109 | 4.2611 | 3.97% | 10.0% | - |
| long_ctx | 10 | 0.1150 | 2.5747 | 6.91% | 90.0% | - |
| citation | 10 | 0.1132 | 2.0058 | 3.05% | 100.0% | - |
| json | 10 | 0.0464 | 10.4825 | 0.32% | 80.0% | - |
