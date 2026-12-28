# facet compare: `fp16` → `kv_int8` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0015` / `0.0015` / `0.5684` nats
- **Top-1 Flip Rate:** `0.28%` (`5/1760`)
- **Throughput:** `20.26` → `212.91` tok/s (`10.51x`) · **VRAM:** `4660.6` → `4697.8` MB (`--0.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0055 | 0.5684 | 0.29% | 50.0% | - |
| long_ctx | 10 | 0.0012 | 0.0568 | 0.55% | 90.0% | - |
| citation | 10 | 0.0008 | 0.0359 | 0.00% | 100.0% | - |
| arithmetic | 10 | 0.0005 | 0.1242 | 0.34% | 10.0% | - |
| refusal | 10 | 0.0003 | 0.0019 | 0.00% | 100.0% | - |
| json | 10 | 0.0001 | 0.0093 | 0.00% | 80.0% | - |
