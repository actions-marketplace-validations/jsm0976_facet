# facet compare: `fp16` → `int4` (preview-synthetic-3b)

- **Shared prompts:** 6 · **Aligned tokens:** 31
- **Mean / p95 / Max KL:** `0.1053` / `0.7378` / `0.9065` nats
- **Top-1 Flip Rate:** `12.90%` (`4/31`)
- **VRAM:** `6420.0` → `2680.0` MB (`-58.3%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 1 | 0.3384 | 0.9065 | 33.33% | 100.0% | 0.0% |
| arithmetic | 1 | 0.1286 | 0.7378 | 16.67% | 100.0% | 0.0% |
| json | 1 | 0.1234 | 0.6282 | 16.67% | 100.0% | 0.0% |
| citation | 1 | 0.0969 | 0.5376 | 16.67% | 100.0% | 0.0% |
| grammar | 1 | 0.0202 | 0.0916 | 0.00% | 100.0% | 100.0% |
| long_ctx | 1 | 0.0088 | 0.0167 | 0.00% | 100.0% | 100.0% |
