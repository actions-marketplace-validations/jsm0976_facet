# facet compare: `fp16` → `q8_0` (Qwen/Qwen2.5-7B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1201
- **Mean / p95 / Max KL:** `0.0271` / `0.0057` / `16.1181` nats
- **Top-1 Flip Rate:** `1.17%` (`14/1201`)
- **Throughput:** `6.31` → `30.09` tok/s (`4.77x`) · **VRAM:** `8246.0` → `7532.0` MB (`-8.7%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 10 | 0.0450 | 16.1181 | 1.17% | 30.0% | - |
| citation | 10 | 0.0087 | 0.2683 | 6.15% | 70.0% | - |
| grammar | 10 | 0.0071 | 0.9583 | 0.66% | 40.0% | - |
| long_ctx | 10 | 0.0027 | 0.2397 | 1.76% | 100.0% | - |
| json | 10 | 0.0011 | 0.2052 | 0.00% | 90.0% | - |
| refusal | 10 | 0.0004 | 0.0152 | 0.00% | 100.0% | - |
