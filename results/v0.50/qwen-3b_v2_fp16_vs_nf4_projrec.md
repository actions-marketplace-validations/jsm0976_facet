# facet compare: `fp16` → `nf4+f4(mlp,attn)` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.3230` / `1.5229` / `15.9612` nats
- **Top-1 Flip Rate:** `10.25%` (`179/1746`)
- **Throughput:** `17.5` → `215.43` tok/s (`12.31x`) · **VRAM:** `5992.6` → `2660.0` MB (`-55.6%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.7606 | 15.9612 | 15.33% | 100.0% | - |
| grammar | 10 | 0.5971 | 8.7965 | 14.21% | 20.0% | - |
| long_ctx | 10 | 0.3984 | 14.9735 | 12.15% | 90.0% | - |
| arithmetic | 10 | 0.2948 | 7.6883 | 8.59% | 10.0% | - |
| citation | 10 | 0.1798 | 5.9017 | 8.00% | 100.0% | - |
| json | 10 | 0.1429 | 11.0401 | 4.45% | 60.0% | - |
