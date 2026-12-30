# facet compare: `fp16` → `int8` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14533
- **Mean / p95 / Max KL:** `0.0382` / `0.1226` / `16.1181` nats
- **Top-1 Flip Rate:** `3.35%` (`487/14533`)
- **Throughput:** `20.25` → `835.56` tok/s (`41.26x`) · **VRAM:** `4173.0` → `2831.2` MB (`-32.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.0556 | 16.1181 | 3.28% | 70.0% | - |
| refusal | 10 | 0.0546 | 14.0291 | 4.49% | 90.0% | - |
| grammar | 10 | 0.0448 | 16.1181 | 4.38% | 20.0% | - |
| citation | 10 | 0.0426 | 16.1181 | 3.51% | 100.0% | - |
| json | 10 | 0.0203 | 1.4917 | 2.96% | 40.0% | - |
| arithmetic | 10 | 0.0138 | 1.7704 | 1.76% | 40.0% | - |
