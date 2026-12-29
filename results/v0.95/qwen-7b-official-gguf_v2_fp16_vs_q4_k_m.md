# facet compare: `fp16` → `q4_k_m` (Qwen/Qwen2.5-7B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1201
- **Mean / p95 / Max KL:** `0.1804` / `0.4134` / `16.1181` nats
- **Top-1 Flip Rate:** `5.00%` (`60/1201`)
- **Throughput:** `6.31` → `42.23` tok/s (`6.7x`) · **VRAM:** `8246.0` → `4615.0` MB (`-44.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.4566 | 12.5020 | 7.69% | 70.0% | - |
| arithmetic | 10 | 0.2639 | 16.1181 | 5.24% | 30.0% | - |
| long_ctx | 10 | 0.2117 | 16.1181 | 5.29% | 100.0% | - |
| grammar | 10 | 0.1135 | 4.0524 | 7.24% | 40.0% | - |
| json | 10 | 0.0165 | 2.1409 | 1.61% | 90.0% | - |
| refusal | 10 | 0.0035 | 0.0864 | 8.00% | 100.0% | - |
