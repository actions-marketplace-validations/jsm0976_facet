# facet compare: `fp16` → `kv_int4_kivi_sink` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14533
- **Mean / p95 / Max KL:** `0.0415` / `0.1202` / `16.1181` nats
- **Top-1 Flip Rate:** `3.21%` (`466/14533`)
- **Throughput:** `20.25` → `1070.57` tok/s (`52.86x`) · **VRAM:** `4173.0` → `4173.0` MB (`-0.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.0707 | 16.1181 | 3.40% | 70.0% | - |
| refusal | 10 | 0.0546 | 5.9878 | 4.28% | 90.0% | - |
| citation | 10 | 0.0543 | 16.1181 | 3.39% | 100.0% | - |
| grammar | 10 | 0.0403 | 16.1180 | 4.02% | 20.0% | - |
| json | 10 | 0.0228 | 2.4202 | 2.55% | 40.0% | - |
| arithmetic | 10 | 0.0121 | 2.7259 | 1.84% | 40.0% | - |
