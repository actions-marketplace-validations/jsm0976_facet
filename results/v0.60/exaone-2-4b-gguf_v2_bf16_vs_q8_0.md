# facet compare: `bf16` → `q8_0` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0040` / `0.0044` / `0.6570` nats
- **Top-1 Flip Rate:** `0.74%` (`13/1760`)
- **Throughput:** `64.75` → `65.37` tok/s (`1.01x`) · **VRAM:** `5142.0` → `2986.0` MB (`-41.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0152 | 0.5657 | 1.17% | 50.0% | - |
| citation | 10 | 0.0037 | 0.2091 | 0.00% | 100.0% | - |
| long_ctx | 10 | 0.0025 | 0.5145 | 1.10% | 90.0% | - |
| arithmetic | 10 | 0.0024 | 0.6570 | 0.52% | 10.0% | - |
| refusal | 10 | 0.0018 | 0.0222 | 0.00% | 100.0% | - |
| json | 10 | 0.0001 | 0.0171 | 0.63% | 80.0% | - |
