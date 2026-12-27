# facet compare: `bf16` → `nf4` (Qwen/Qwen2.5-7B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1225
- **Mean / p95 / Max KL:** `0.1686` / `0.5382` / `16.1181` nats
- **Top-1 Flip Rate:** `7.67%` (`94/1225`)
- **Throughput:** `1.61` → `161.86` tok/s (`100.36x`) · **VRAM:** `9754.7` → `5614.0` MB (`-42.4%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.4217 | 12.8551 | 6.94% | 100.0% | - |
| refusal | 10 | 0.3099 | 9.6053 | 6.00% | 100.0% | - |
| arithmetic | 10 | 0.2732 | 16.1181 | 10.10% | 20.0% | - |
| citation | 10 | 0.1798 | 6.4745 | 5.33% | 60.0% | - |
| grammar | 10 | 0.1620 | 10.3598 | 9.87% | 40.0% | - |
| json | 10 | 0.0264 | 2.1666 | 2.80% | 90.0% | - |
