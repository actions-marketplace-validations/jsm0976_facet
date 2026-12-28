# facet compare: `fp16` → `nf4+f4(down,o)` (LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1760
- **Mean / p95 / Max KL:** `0.0825` / `0.4164` / `4.1603` nats
- **Top-1 Flip Rate:** `5.06%` (`89/1760`)
- **Throughput:** `20.26` → `211.11` tok/s (`10.42x`) · **VRAM:** `4660.6` → `2653.3` MB (`-43.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.4685 | 2.0017 | 26.67% | 100.0% | - |
| grammar | 10 | 0.1850 | 4.1603 | 10.82% | 50.0% | - |
| citation | 10 | 0.0926 | 2.8263 | 3.05% | 100.0% | - |
| arithmetic | 10 | 0.0914 | 2.4729 | 3.10% | 10.0% | - |
| long_ctx | 10 | 0.0891 | 2.6158 | 6.08% | 90.0% | - |
| json | 10 | 0.0056 | 0.5273 | 0.00% | 80.0% | - |
