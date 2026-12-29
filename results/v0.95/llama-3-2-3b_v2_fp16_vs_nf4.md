# facet compare: `fp16` → `nf4` (unsloth/Llama-3.2-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1440
- **Mean / p95 / Max KL:** `0.1343` / `0.6583` / `9.9421` nats
- **Top-1 Flip Rate:** `6.25%` (`90/1440`)
- **Throughput:** `20.89` → `250.03` tok/s (`11.97x`) · **VRAM:** `6251.6` → `2383.1` MB (`-61.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.6975 | 9.9421 | 4.76% | 80.0% | - |
| grammar | 10 | 0.4012 | 3.0803 | 18.02% | 10.0% | - |
| arithmetic | 10 | 0.2034 | 2.3888 | 4.28% | 40.0% | - |
| long_ctx | 10 | 0.1807 | 9.1901 | 8.33% | 90.0% | - |
| refusal | 10 | 0.1058 | 1.5832 | 2.00% | 100.0% | - |
| json | 10 | 0.0572 | 1.6241 | 3.15% | 80.0% | - |
