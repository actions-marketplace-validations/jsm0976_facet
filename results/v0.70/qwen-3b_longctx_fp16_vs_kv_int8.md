# facet compare: `fp16` → `kv_int8` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `0.0001` / `0.0001` / `0.0027` nats
- **Top-1 Flip Rate:** `0.00%` (`0/107`)
- **Throughput:** `2.95` → `4.84` tok/s (`1.64x`) · **VRAM:** `9083.3` → `9093.9` MB (`--0.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0001 | 0.0027 | 0.00% | 100.0% | - |
