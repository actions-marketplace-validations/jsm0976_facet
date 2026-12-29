# facet compare: `fp16` → `kv_int4` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 90
- **Mean / p95 / Max KL:** `0.0312` / `0.2182` / `0.9413` nats
- **Top-1 Flip Rate:** `2.22%` (`2/90`)
- **Throughput:** `2.64` → `2.86` tok/s (`1.08x`) · **VRAM:** `10078.2` → `10081.1` MB (`--0.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0187 | 0.9413 | 2.22% | 100.0% | - |
