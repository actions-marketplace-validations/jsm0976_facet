# facet compare: `fp16` → `kv_int4_kivi_sink` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0196` / `0.0695` / `1.6395` nats
- **Top-1 Flip Rate:** `1.88%` (`33/1760`)
- **Throughput:** `20.26` → `216.65` tok/s (`10.69x`) · **VRAM:** `4660.6` → `4697.8` MB (`--0.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.0451 | 1.3453 | 3.51% | 50.0% | - |
| arithmetic | 10 | 0.0302 | 0.9557 | 1.03% | 10.0% | - |
| citation | 10 | 0.0283 | 0.6849 | 2.29% | 100.0% | - |
| long_ctx | 10 | 0.0278 | 1.6395 | 3.31% | 90.0% | - |
| refusal | 10 | 0.0146 | 0.1043 | 0.00% | 100.0% | - |
| json | 10 | 0.0021 | 0.3060 | 0.00% | 80.0% | - |
