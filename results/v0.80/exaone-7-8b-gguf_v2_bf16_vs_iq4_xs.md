# facet compare: `bf16` → `iq4_xs` (LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1683
- **Mean / p95 / Max KL:** `0.0986` / `0.2167` / `16.1181` nats
- **Top-1 Flip Rate:** `4.04%` (`68/1683`)
- **Throughput:** `5.18` → `47.17` tok/s (`9.1x`) · **VRAM:** `7551.0` → `4441.0` MB (`-41.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.2955 | 14.2990 | 3.85% | 100.0% | - |
| long_ctx | 10 | 0.1223 | 16.1166 | 5.23% | 100.0% | - |
| arithmetic | 10 | 0.1044 | 16.1181 | 3.62% | 0.0% | - |
| grammar | 10 | 0.1006 | 4.7588 | 5.20% | 40.0% | - |
| json | 10 | 0.0141 | 1.0249 | 1.93% | 80.0% | - |
| refusal | 10 | 0.0001 | 0.0013 | 10.00% | 100.0% | - |
