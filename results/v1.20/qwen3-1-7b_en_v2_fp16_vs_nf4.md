# facet compare: `fp16` → `nf4` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14024
- **Mean / p95 / Max KL:** `0.2422` / `1.2110` / `16.0091` nats
- **Top-1 Flip Rate:** `10.73%` (`1505/14024`)
- **Throughput:** `19.66` → `1238.09` tok/s (`62.96x`) · **VRAM:** `4173.0` → `2178.7` MB (`-47.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.3847 | 15.9974 | 11.63% | 100.0% | - |
| refusal | 10 | 0.2650 | 9.7174 | 12.54% | 10.0% | - |
| citation | 10 | 0.2596 | 16.0091 | 10.28% | 100.0% | - |
| grammar | 10 | 0.2530 | 15.4357 | 11.99% | 60.0% | - |
| json | 10 | 0.2287 | 15.0337 | 10.90% | 100.0% | - |
| arithmetic | 10 | 0.1201 | 10.7784 | 7.42% | 10.0% | - |
