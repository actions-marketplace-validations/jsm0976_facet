# facet compare: `fp16` → `nf4+f4l4(attn)` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.3290` / `1.5805` / `15.6249` nats
- **Top-1 Flip Rate:** `10.65%` (`186/1746`)
- **Throughput:** `17.5` → `220.88` tok/s (`12.62x`) · **VRAM:** `5992.6` → `2328.4` MB (`-61.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.7482 | 10.6201 | 18.25% | 100.0% | - |
| grammar | 10 | 0.4947 | 6.9284 | 14.74% | 20.0% | - |
| arithmetic | 10 | 0.4329 | 10.0639 | 8.59% | 10.0% | - |
| long_ctx | 10 | 0.3324 | 14.3677 | 11.62% | 90.0% | - |
| citation | 10 | 0.1986 | 15.6249 | 8.00% | 100.0% | - |
| json | 10 | 0.1720 | 11.4072 | 6.48% | 60.0% | - |
