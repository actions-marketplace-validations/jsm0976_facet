# facet compare: `fp16` → `int8` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 180 · **Aligned tokens:** 4056
- **Mean / p95 / Max KL:** `0.1447` / `0.6927` / `12.2492` nats
- **Top-1 Flip Rate:** `6.93%` (`281/4056`)
- **Throughput:** `19.32` → `89.76` tok/s (`4.65x`) · **VRAM:** `5973.0` → `3530.5` MB (`-40.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 30 | 0.2519 | 6.1915 | 9.22% | 40.0% | - |
| grammar | 30 | 0.1551 | 12.2492 | 11.64% | 46.7% | - |
| citation | 30 | 0.1538 | 9.3654 | 7.54% | 90.0% | - |
| long_ctx | 30 | 0.1346 | 12.2487 | 5.30% | 96.7% | - |
| json | 30 | 0.0568 | 3.8681 | 3.87% | 73.3% | - |
| refusal | 30 | 0.0306 | 3.7565 | 1.70% | 100.0% | - |
