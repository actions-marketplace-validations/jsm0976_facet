# facet compare: `bf16` → `q4_k_m` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.1111` / `0.2889` / `16.1181` nats
- **Top-1 Flip Rate:** `4.43%` (`78/1760`)
- **Throughput:** `64.75` → `75.45` tok/s (`1.17x`) · **VRAM:** `5142.0` → `1970.0` MB (`-61.7%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 10 | 0.3150 | 16.1181 | 4.31% | 10.0% | - |
| grammar | 10 | 0.1532 | 14.6438 | 7.31% | 50.0% | - |
| long_ctx | 10 | 0.0707 | 4.8985 | 4.14% | 90.0% | - |
| citation | 10 | 0.0320 | 0.5467 | 2.29% | 100.0% | - |
| refusal | 10 | 0.0176 | 0.0685 | 0.00% | 100.0% | - |
| json | 10 | 0.0017 | 0.0765 | 3.17% | 80.0% | - |
