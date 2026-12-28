# facet compare: `fp16` → `nf4_kv_int4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `16.1150` / `16.1181` / `16.1181` nats
- **Top-1 Flip Rate:** `100.00%` (`107/107`)
- **Throughput:** `2.95` → `5.22` tok/s (`1.77x`) · **VRAM:** `9083.3` → `5174.2` MB (`-43.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 16.1150 | 16.1181 | 100.00% | 100.0% | - |
