# facet compare: `fp16` → `kv_int4_sink` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `9.5547` / `16.1180` / `16.1181` nats
- **Top-1 Flip Rate:** `77.78%` (`1358/1746`)
- **Throughput:** `17.5` → `187.96` tok/s (`10.74x`) · **VRAM:** `5992.6` → `6048.3` MB (`--0.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 11.5593 | 16.1180 | 86.86% | 100.0% | - |
| grammar | 10 | 10.4912 | 16.1180 | 76.32% | 20.0% | - |
| long_ctx | 10 | 9.8997 | 16.1181 | 78.35% | 90.0% | - |
| arithmetic | 10 | 9.7762 | 16.1181 | 82.38% | 10.0% | - |
| citation | 10 | 9.0817 | 16.1181 | 72.67% | 100.0% | - |
| json | 10 | 7.8109 | 16.1181 | 67.21% | 60.0% | - |
