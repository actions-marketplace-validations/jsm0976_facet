# facet compare: `fp16` → `kv_int4_kivi_sink` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1440
- **Mean / p95 / Max KL:** `0.0300` / `0.1333` / `8.9725` nats
- **Top-1 Flip Rate:** `2.22%` (`32/1440`)
- **Throughput:** `20.89` → `190.85` tok/s (`9.14x`) · **VRAM:** `6251.6` → `6298.5` MB (`--0.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 10 | 0.0808 | 1.2855 | 1.95% | 40.0% | - |
| long_ctx | 10 | 0.0552 | 8.9725 | 3.79% | 90.0% | - |
| grammar | 10 | 0.0349 | 0.4536 | 1.80% | 10.0% | - |
| citation | 10 | 0.0206 | 1.0456 | 2.04% | 80.0% | - |
| json | 10 | 0.0095 | 0.2465 | 0.90% | 80.0% | - |
| refusal | 10 | 0.0081 | 0.1058 | 0.00% | 100.0% | - |
