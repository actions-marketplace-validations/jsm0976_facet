# facet compare: `fp16` → `kv_int4_sink` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `16.1150` / `16.1181` / `16.1181` nats
- **Top-1 Flip Rate:** `100.00%` (`107/107`)
- **Throughput:** `2.95` → `5.29` tok/s (`1.79x`) · **VRAM:** `9083.3` → `9088.9` MB (`--0.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 16.1150 | 16.1181 | 100.00% | 100.0% | - |
