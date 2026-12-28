# facet compare: `fp16` → `nf4_kv_int4_kivi_sink` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `0.0009` / `0.0056` / `0.0416` nats
- **Top-1 Flip Rate:** `0.00%` (`0/107`)
- **Throughput:** `2.95` → `5.25` tok/s (`1.78x`) · **VRAM:** `9083.3` → `5174.4` MB (`-43.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0009 | 0.0416 | 0.00% | 100.0% | - |
