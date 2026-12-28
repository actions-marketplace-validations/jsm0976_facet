# facet compare: `bf16` → `iq4_xs_ko_en` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0587` / `0.2924` / `9.2173` nats
- **Top-1 Flip Rate:** `4.43%` (`78/1760`)
- **Throughput:** `64.75` → `93.86` tok/s (`1.45x`) · **VRAM:** `5142.0` → `1836.0` MB (`-64.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.1248 | 2.7828 | 7.89% | 50.0% | - |
| arithmetic | 10 | 0.0924 | 9.2173 | 4.31% | 10.0% | - |
| long_ctx | 10 | 0.0575 | 1.7037 | 4.97% | 90.0% | - |
| refusal | 10 | 0.0387 | 0.2798 | 3.33% | 100.0% | - |
| citation | 10 | 0.0382 | 0.5421 | 2.29% | 100.0% | - |
| json | 10 | 0.0114 | 0.5152 | 1.27% | 80.0% | - |
