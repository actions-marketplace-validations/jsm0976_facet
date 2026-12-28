# facet compare: `fp16` → `q4_k_m` (Qwen/Qwen2.5-7B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1201
- **Mean / p95 / Max KL:** `0.2495` / `0.5019` / `16.1181` nats
- **Top-1 Flip Rate:** `6.91%` (`83/1201`)
- **Throughput:** `6.25` → `43.69` tok/s (`6.99x`) · **VRAM:** `8200.0` → `4668.0` MB (`-43.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.4499 | 14.0831 | 6.15% | 70.0% | - |
| arithmetic | 10 | 0.3880 | 16.1181 | 7.96% | 30.0% | - |
| long_ctx | 10 | 0.2639 | 15.0076 | 7.06% | 100.0% | - |
| refusal | 10 | 0.2265 | 10.9639 | 14.00% | 100.0% | - |
| grammar | 10 | 0.0837 | 4.2247 | 11.18% | 40.0% | - |
| json | 10 | 0.0155 | 1.5818 | 0.80% | 90.0% | - |
