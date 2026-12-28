# facet compare: `fp16` → `kv_int4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `15.8555` / `16.1181` / `16.1181` nats
- **Top-1 Flip Rate:** `100.00%` (`107/107`)
- **Throughput:** `2.95` → `4.61` tok/s (`1.56x`) · **VRAM:** `9083.3` → `9093.9` MB (`--0.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 15.8333 | 16.1181 | 100.00% | 100.0% | - |
