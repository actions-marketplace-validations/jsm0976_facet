# facet compare: `fp16` → `q8_0` (Qwen/Qwen2.5-3B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1508
- **Mean / p95 / Max KL:** `0.0369` / `0.0348` / `7.7609` nats
- **Top-1 Flip Rate:** `2.12%` (`32/1508`)
- **Throughput:** `51.53` → `53.94` tok/s (`1.05x`) · **VRAM:** `6262.0` → `3526.0` MB (`-43.7%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.4215 | 7.1026 | 2.90% | 10.0% | - |
| refusal | 10 | 0.2923 | 7.7609 | 4.00% | 100.0% | - |
| arithmetic | 10 | 0.1102 | 5.3163 | 2.30% | 10.0% | - |
| citation | 10 | 0.0445 | 2.1197 | 5.50% | 100.0% | - |
| long_ctx | 10 | 0.0180 | 1.7963 | 1.51% | 100.0% | - |
| json | 10 | 0.0057 | 0.7013 | 0.81% | 70.0% | - |
