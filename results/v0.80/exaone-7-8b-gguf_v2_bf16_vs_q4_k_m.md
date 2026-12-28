# facet compare: `bf16` → `q4_k_m` (LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1683
- **Mean / p95 / Max KL:** `0.0917` / `0.2037` / `16.1181` nats
- **Top-1 Flip Rate:** `3.45%` (`58/1683`)
- **Throughput:** `5.18` → `44.56` tok/s (`8.6x`) · **VRAM:** `7551.0` → `4817.0` MB (`-36.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.4728 | 13.5640 | 3.85% | 100.0% | - |
| long_ctx | 10 | 0.1085 | 16.1164 | 3.03% | 100.0% | - |
| grammar | 10 | 0.1037 | 5.9427 | 5.20% | 40.0% | - |
| arithmetic | 10 | 0.0745 | 16.1181 | 3.62% | 0.0% | - |
| json | 10 | 0.0043 | 0.2318 | 0.64% | 80.0% | - |
| refusal | 10 | 0.0001 | 0.0016 | 16.67% | 100.0% | - |
