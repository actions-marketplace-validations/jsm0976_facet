# facet compare: `fp16` → `nf4` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14533
- **Mean / p95 / Max KL:** `0.2708` / `1.3090` / `16.1181` nats
- **Top-1 Flip Rate:** `10.39%` (`1510/14533`)
- **Throughput:** `20.25` → `1299.41` tok/s (`64.16x`) · **VRAM:** `4173.0` → `2178.7` MB (`-47.8%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.4203 | 15.3622 | 13.73% | 90.0% | - |
| citation | 10 | 0.2821 | 16.1181 | 11.34% | 100.0% | - |
| json | 10 | 0.2790 | 14.1608 | 10.80% | 40.0% | - |
| grammar | 10 | 0.2782 | 15.3364 | 11.88% | 20.0% | - |
| long_ctx | 10 | 0.2663 | 16.1181 | 8.16% | 70.0% | - |
| arithmetic | 10 | 0.1504 | 15.7211 | 7.30% | 40.0% | - |
