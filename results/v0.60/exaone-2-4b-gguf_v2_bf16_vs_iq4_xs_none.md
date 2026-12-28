# facet compare: `bf16` → `iq4_xs_none` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0912` / `0.4167` / `16.1181` nats
- **Top-1 Flip Rate:** `4.09%` (`72/1760`)
- **Throughput:** `64.75` → `85.98` tok/s (`1.33x`) · **VRAM:** `5142.0` → `1835.0` MB (`-64.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.2050 | 3.3390 | 6.73% | 50.0% | - |
| refusal | 10 | 0.1976 | 1.1313 | 16.67% | 100.0% | - |
| arithmetic | 10 | 0.1502 | 16.1181 | 3.79% | 10.0% | - |
| long_ctx | 10 | 0.0881 | 3.0964 | 4.42% | 90.0% | - |
| citation | 10 | 0.0594 | 1.3134 | 2.29% | 100.0% | - |
| json | 10 | 0.0104 | 0.8823 | 0.95% | 80.0% | - |
