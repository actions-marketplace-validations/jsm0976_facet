# facet compare: `fp16` → `q4_k_m` (Qwen/Qwen2.5-3B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1508
- **Mean / p95 / Max KL:** `0.2257` / `0.9148` / `16.1181` nats
- **Top-1 Flip Rate:** `6.83%` (`103/1508`)
- **Throughput:** `51.53` → `65.21` tok/s (`1.27x`) · **VRAM:** `6262.0` → `2240.0` MB (`-64.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 1.0023 | 16.1181 | 11.59% | 10.0% | - |
| refusal | 10 | 0.4540 | 9.3562 | 6.00% | 100.0% | - |
| arithmetic | 10 | 0.3480 | 15.2634 | 8.29% | 10.0% | - |
| citation | 10 | 0.2391 | 7.9537 | 6.42% | 100.0% | - |
| long_ctx | 10 | 0.1746 | 16.1181 | 6.40% | 100.0% | - |
| json | 10 | 0.0855 | 11.6526 | 2.85% | 70.0% | - |
