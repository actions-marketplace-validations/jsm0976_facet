# facet compare: `fp16` → `kv_int4_kivi_sink` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.1023` / `0.4413` / `14.8727` nats
- **Top-1 Flip Rate:** `4.70%` (`82/1746`)
- **Throughput:** `17.5` → `189.43` tok/s (`10.82x`) · **VRAM:** `5992.6` → `6048.3` MB (`--0.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.2563 | 8.2264 | 10.00% | 20.0% | - |
| long_ctx | 10 | 0.1167 | 14.8727 | 4.93% | 90.0% | - |
| citation | 10 | 0.1167 | 6.0653 | 5.33% | 100.0% | - |
| arithmetic | 10 | 0.1124 | 2.3158 | 2.86% | 10.0% | - |
| refusal | 10 | 0.0927 | 7.1826 | 5.11% | 100.0% | - |
| json | 10 | 0.0437 | 3.5708 | 2.83% | 60.0% | - |
