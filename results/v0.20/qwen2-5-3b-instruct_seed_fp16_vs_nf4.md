# facet compare: `fp16` → `nf4` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 12 · **Aligned tokens:** 434
- **Mean / p95 / Max KL:** `0.3239` / `1.6385` / `10.1770` nats
- **Top-1 Flip Rate:** `14.29%` (`62/434`)
- **Throughput:** `12.95` → `224.45` tok/s (`17.33x`) · **VRAM:** `5941.2` → `2141.9` MB (`-63.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 2 | 0.6581 | 4.2876 | 10.14% | 50.0% | - |
| long_ctx | 2 | 0.4523 | 5.3982 | 20.99% | 50.0% | - |
| refusal | 2 | 0.4204 | 4.5885 | 14.89% | 100.0% | - |
| grammar | 2 | 0.3052 | 10.1770 | 20.25% | 50.0% | - |
| citation | 2 | 0.2264 | 1.5845 | 10.14% | 100.0% | - |
| json | 2 | 0.0231 | 0.7365 | 2.38% | 100.0% | - |
