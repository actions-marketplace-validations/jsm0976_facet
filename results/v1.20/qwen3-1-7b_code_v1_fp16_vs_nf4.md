# facet compare: `fp16` → `nf4` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 30 · **Aligned tokens:** 7680
- **Mean / p95 / Max KL:** `0.2837` / `1.5363` / `16.1098` nats
- **Top-1 Flip Rate:** `11.32%` (`869/7680`)
- **Throughput:** `20.24` → `1296.69` tok/s (`64.06x`) · **VRAM:** `4173.0` → `2178.7` MB (`-47.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| code | 30 | 0.2837 | 16.1098 | 11.32% | 56.7% | - |
