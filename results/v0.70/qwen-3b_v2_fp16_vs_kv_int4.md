# facet compare: `fp16` → `kv_int4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `10.0005` / `16.1181` / `16.1181` nats
- **Top-1 Flip Rate:** `79.15%` (`1382/1746`)
- **Throughput:** `17.5` → `182.19` tok/s (`10.41x`) · **VRAM:** `5992.6` → `6048.3` MB (`--0.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 11.6698 | 16.1180 | 83.94% | 100.0% | - |
| grammar | 10 | 11.4696 | 16.1180 | 81.58% | 20.0% | - |
| arithmetic | 10 | 10.1282 | 16.1181 | 82.16% | 10.0% | - |
| long_ctx | 10 | 10.0671 | 16.1181 | 80.11% | 90.0% | - |
| citation | 10 | 9.2111 | 16.1181 | 74.00% | 100.0% | - |
| json | 10 | 8.9133 | 16.1181 | 70.04% | 60.0% | - |
