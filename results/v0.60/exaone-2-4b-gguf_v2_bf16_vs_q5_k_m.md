# facet compare: `bf16` → `q5_k_m` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0279` / `0.0860` / `8.3089` nats
- **Top-1 Flip Rate:** `2.78%` (`49/1760`)
- **Throughput:** `64.75` → `69.79` tok/s (`1.08x`) · **VRAM:** `5142.0` → `2196.0` MB (`-57.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0417 | 1.1167 | 5.26% | 50.0% | - |
| arithmetic | 10 | 0.0336 | 8.3089 | 2.59% | 10.0% | - |
| citation | 10 | 0.0276 | 0.4557 | 2.29% | 100.0% | - |
| long_ctx | 10 | 0.0241 | 1.6973 | 2.21% | 90.0% | - |
| refusal | 10 | 0.0113 | 0.0630 | 0.00% | 100.0% | - |
| json | 10 | 0.0018 | 0.0733 | 1.59% | 80.0% | - |
