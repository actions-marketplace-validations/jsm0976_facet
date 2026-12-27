# facet compare: `bf16` → `nf4` (LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1674
- **Mean / p95 / Max KL:** `0.0702` / `0.3296` / `9.6960` nats
- **Top-1 Flip Rate:** `2.93%` (`49/1674`)
- **Throughput:** `1.64` → `214.06` tok/s (`130.29x`) · **VRAM:** `10014.9` → `7018.3` MB (`-29.9%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| grammar | 10 | 0.1234 | 3.3677 | 5.67% | 40.0% | - |
| citation | 10 | 0.0897 | 7.7487 | 3.08% | 100.0% | - |
| long_ctx | 10 | 0.0853 | 9.6960 | 4.02% | 100.0% | - |
| json | 10 | 0.0456 | 1.5479 | 0.64% | 80.0% | - |
| arithmetic | 10 | 0.0274 | 1.8092 | 2.41% | 0.0% | - |
| refusal | 10 | 0.0001 | 0.0014 | 0.00% | 100.0% | - |
