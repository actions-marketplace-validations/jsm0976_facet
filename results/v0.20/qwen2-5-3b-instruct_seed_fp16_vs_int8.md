# facet compare: `fp16` → `int8` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 12 · **Aligned tokens:** 434
- **Mean / p95 / Max KL:** `0.1897` / `1.1877` / `4.3633` nats
- **Top-1 Flip Rate:** `8.06%` (`35/434`)
- **Throughput:** `12.95` → `70.48` tok/s (`5.44x`) · **VRAM:** `5941.2` → `3418.2` MB (`-42.5%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 2 | 0.5156 | 4.3633 | 4.35% | 50.0% | - |
| citation | 2 | 0.2756 | 3.8041 | 2.90% | 100.0% | - |
| long_ctx | 2 | 0.2062 | 2.3691 | 17.28% | 50.0% | - |
| refusal | 2 | 0.1702 | 2.0682 | 6.38% | 100.0% | - |
| grammar | 2 | 0.1527 | 3.2300 | 12.66% | 50.0% | - |
| json | 2 | 0.0021 | 0.0215 | 0.00% | 100.0% | - |
