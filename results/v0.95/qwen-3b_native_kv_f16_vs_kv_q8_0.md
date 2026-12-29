# facet compare: `kv_f16` → `kv_q8_0` (Qwen/Qwen2.5-3B-Instruct-GGUF)

- **Shared prompts:** 18 · **Aligned tokens:** 107
- **Mean / p95 / Max KL:** `0.0010` / `0.0011` / `0.0554` nats
- **Top-1 Flip Rate:** `1.87%` (`2/107`)
- **Throughput:** `68.47` → `27.82` tok/s (`0.41x`) · **VRAM:** `3682.0` → `3567.0` MB (`-3.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 18 | 0.0010 | 0.0554 | 1.87% | 100.0% | - |
