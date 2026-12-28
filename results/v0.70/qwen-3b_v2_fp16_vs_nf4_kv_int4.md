# facet compare: `fp16` → `nf4_kv_int4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `9.7299` / `16.1180` / `16.1181` nats
- **Top-1 Flip Rate:** `77.49%` (`1353/1746`)
- **Throughput:** `17.5` → `136.53` tok/s (`7.8x`) · **VRAM:** `5992.6` → `2130.9` MB (`-64.4%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 11.6072 | 16.1180 | 86.84% | 20.0% | - |
| refusal | 10 | 11.0260 | 16.1180 | 78.83% | 100.0% | - |
| long_ctx | 10 | 9.9608 | 16.1181 | 77.29% | 90.0% | - |
| arithmetic | 10 | 9.9300 | 16.1181 | 78.63% | 10.0% | - |
| citation | 10 | 9.7460 | 16.1181 | 69.33% | 100.0% | - |
| json | 10 | 8.6929 | 16.1181 | 72.87% | 60.0% | - |
