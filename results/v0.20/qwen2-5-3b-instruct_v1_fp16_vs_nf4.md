# facet compare: `fp16` → `nf4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 180 · **Aligned tokens:** 4056
- **Mean / p95 / Max KL:** `0.3425` / `1.6297` / `16.0471` nats
- **Top-1 Flip Rate:** `10.80%` (`438/4056`)
- **Throughput:** `19.32` → `222.47` tok/s (`11.52x`) · **VRAM:** `5973.0` → `2191.6` MB (`-63.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 30 | 0.8088 | 16.0471 | 24.11% | 40.0% | - |
| citation | 30 | 0.4313 | 14.4773 | 9.82% | 90.0% | - |
| grammar | 30 | 0.3396 | 15.6919 | 15.01% | 46.7% | - |
| long_ctx | 30 | 0.3138 | 12.6224 | 10.98% | 96.7% | - |
| json | 30 | 0.1381 | 8.2325 | 4.98% | 73.3% | - |
| refusal | 30 | 0.1306 | 10.1564 | 4.55% | 100.0% | - |
