# facet compare: `fp16` → `kv_int4` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1440
- **Mean / p95 / Max KL:** `0.0980` / `0.4831` / `5.7697` nats
- **Top-1 Flip Rate:** `5.35%` (`77/1440`)
- **Throughput:** `20.89` → `169.08` tok/s (`8.09x`) · **VRAM:** `6251.6` → `6298.5` MB (`--0.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.1886 | 5.7697 | 7.07% | 90.0% | - |
| grammar | 10 | 0.1523 | 1.4383 | 9.01% | 10.0% | - |
| arithmetic | 10 | 0.1472 | 1.7794 | 4.28% | 40.0% | - |
| citation | 10 | 0.1157 | 1.0942 | 4.08% | 80.0% | - |
| refusal | 10 | 0.1107 | 1.0414 | 8.00% | 100.0% | - |
| json | 10 | 0.0447 | 1.1350 | 3.15% | 80.0% | - |
