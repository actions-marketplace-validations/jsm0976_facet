# facet compare: `fp16` → `kv_int8` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.0277` / `0.0398` / `16.1166` nats
- **Top-1 Flip Rate:** `1.95%` (`34/1746`)
- **Throughput:** `17.5` → `182.77` tok/s (`10.44x`) · **VRAM:** `5992.6` → `6048.3` MB (`--0.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0698 | 1.4676 | 5.26% | 20.0% | - |
| arithmetic | 10 | 0.0400 | 16.1166 | 1.54% | 10.0% | - |
| citation | 10 | 0.0189 | 1.2324 | 0.67% | 100.0% | - |
| refusal | 10 | 0.0124 | 0.4692 | 2.92% | 100.0% | - |
| long_ctx | 10 | 0.0107 | 0.7184 | 1.58% | 90.0% | - |
| json | 10 | 0.0056 | 0.4864 | 1.21% | 60.0% | - |
