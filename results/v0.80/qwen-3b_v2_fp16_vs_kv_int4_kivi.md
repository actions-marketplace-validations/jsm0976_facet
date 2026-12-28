# facet compare: `fp16` → `kv_int4_kivi` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.1296` / `0.5224` / `15.1881` nats
- **Top-1 Flip Rate:** `5.50%` (`96/1746`)
- **Throughput:** `17.5` → `192.91` tok/s (`11.02x`) · **VRAM:** `5992.6` → `6048.3` MB (`--0.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.1778 | 9.5333 | 8.42% | 20.0% | - |
| refusal | 10 | 0.1728 | 8.9747 | 6.57% | 100.0% | - |
| long_ctx | 10 | 0.1704 | 15.1881 | 6.87% | 90.0% | - |
| citation | 10 | 0.1478 | 6.2240 | 6.00% | 100.0% | - |
| arithmetic | 10 | 0.1381 | 2.2865 | 3.96% | 10.0% | - |
| json | 10 | 0.0291 | 1.8518 | 2.02% | 60.0% | - |
