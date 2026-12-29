# facet compare: `fp16` → `kv_int4_kivi_sink` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 90
- **Mean / p95 / Max KL:** `0.0116` / `0.0298` / `0.7308` nats
- **Top-1 Flip Rate:** `0.00%` (`0/90`)
- **Throughput:** `2.64` → `2.84` tok/s (`1.07x`) · **VRAM:** `10078.2` → `10080.4` MB (`--0.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0054 | 0.7308 | 0.00% | 100.0% | - |
