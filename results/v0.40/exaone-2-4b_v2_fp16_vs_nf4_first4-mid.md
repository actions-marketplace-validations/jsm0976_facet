# facet compare: `fp16` → `nf4+first4-mid` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0624` / `0.3033` / `4.3437` nats
- **Top-1 Flip Rate:** `4.26%` (`75/1760`)
- **Throughput:** `20.26` → `284.2` tok/s (`14.02x`) · **VRAM:** `4660.6` → `4220.0` MB (`-9.5%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.1439 | 4.3437 | 9.94% | 50.0% | - |
| refusal | 10 | 0.1323 | 0.6016 | 6.67% | 100.0% | - |
| arithmetic | 10 | 0.0845 | 1.5384 | 2.59% | 10.0% | - |
| long_ctx | 10 | 0.0727 | 2.4258 | 5.52% | 90.0% | - |
| citation | 10 | 0.0578 | 1.4146 | 3.05% | 100.0% | - |
| json | 10 | 0.0032 | 0.3043 | 0.00% | 80.0% | - |
