# facet compare: `fp16` → `q5_k_m` (Qwen/Qwen2.5-3B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1508
- **Mean / p95 / Max KL:** `0.1262` / `0.3582` / `16.1181` nats
- **Top-1 Flip Rate:** `4.38%` (`66/1508`)
- **Throughput:** `51.53` → `67.31` tok/s (`1.31x`) · **VRAM:** `6262.0` → `2494.0` MB (`-60.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.4641 | 16.1181 | 7.25% | 10.0% | - |
| citation | 10 | 0.3995 | 7.7290 | 4.59% | 100.0% | - |
| refusal | 10 | 0.2541 | 7.0011 | 4.00% | 100.0% | - |
| arithmetic | 10 | 0.1904 | 7.7498 | 4.61% | 10.0% | - |
| long_ctx | 10 | 0.0895 | 16.1181 | 3.58% | 100.0% | - |
| json | 10 | 0.0458 | 2.4647 | 4.06% | 70.0% | - |
