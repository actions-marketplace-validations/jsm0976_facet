# facet compare: `fp16` → `nf4_kv_int4_kivi_sink` (Qwen/Qwen2.5-3B-Instruct)

- **Shared prompts:** 60 · **Aligned tokens:** 1746
- **Mean / p95 / Max KL:** `0.3687` / `1.6919` / `16.0271` nats
- **Top-1 Flip Rate:** `12.08%` (`211/1746`)
- **Throughput:** `17.5` → `145.54` tok/s (`8.32x`) · **VRAM:** `5992.6` → `2131.9` MB (`-64.4%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| refusal | 10 | 0.8044 | 10.8648 | 18.25% | 100.0% | - |
| arithmetic | 10 | 0.7911 | 16.0271 | 11.89% | 10.0% | - |
| grammar | 10 | 0.5618 | 7.0166 | 14.74% | 20.0% | - |
| citation | 10 | 0.3967 | 15.6874 | 8.67% | 100.0% | - |
| long_ctx | 10 | 0.3401 | 14.5445 | 13.03% | 90.0% | - |
| json | 10 | 0.1728 | 11.4075 | 6.88% | 60.0% | - |
