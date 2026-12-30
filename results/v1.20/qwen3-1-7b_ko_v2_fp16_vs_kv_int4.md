# facet compare: `fp16` → `kv_int4` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14533
- **Mean / p95 / Max KL:** `12.6351` / `16.1181` / `16.1181` nats
- **Top-1 Flip Rate:** `92.58%` (`13454/14533`)
- **Throughput:** `20.25` → `1048.59` tok/s (`51.77x`) · **VRAM:** `4173.0` → `4173.0` MB (`-0.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 13.9632 | 16.1181 | 96.80% | 70.0% | - |
| refusal | 10 | 13.1027 | 16.1181 | 94.07% | 90.0% | - |
| json | 10 | 12.8318 | 16.1181 | 93.19% | 40.0% | - |
| citation | 10 | 12.7795 | 16.1181 | 92.78% | 100.0% | - |
| grammar | 10 | 12.4593 | 16.1181 | 92.42% | 20.0% | - |
| arithmetic | 10 | 10.8181 | 16.1181 | 86.60% | 40.0% | - |
