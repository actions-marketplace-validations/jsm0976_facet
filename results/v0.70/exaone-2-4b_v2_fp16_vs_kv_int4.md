# facet compare: `fp16` → `kv_int4` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.1202` / `0.6056` / `8.5781` nats
- **Top-1 Flip Rate:** `5.74%` (`101/1760`)
- **Throughput:** `20.26` → `172.71` tok/s (`8.52x`) · **VRAM:** `4660.6` → `4697.8` MB (`--0.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.2382 | 3.8808 | 11.40% | 50.0% | - |
| long_ctx | 10 | 0.2124 | 8.5781 | 8.01% | 90.0% | - |
| arithmetic | 10 | 0.2027 | 4.2785 | 4.14% | 10.0% | - |
| citation | 10 | 0.1482 | 3.5916 | 3.82% | 100.0% | - |
| refusal | 10 | 0.1397 | 0.4849 | 0.00% | 100.0% | - |
| json | 10 | 0.0148 | 0.5951 | 1.27% | 80.0% | - |
