# facet compare: `fp16` → `kv_int4_kivi_sink` (Qwen/Qwen3-1.7B)

- **Shared prompts:** 60 · **Aligned tokens:** 14024
- **Mean / p95 / Max KL:** `0.0232` / `0.0901` / `13.3608` nats
- **Top-1 Flip Rate:** `2.90%` (`407/14024`)
- **Throughput:** `19.66` → `1071.12` tok/s (`54.47x`) · **VRAM:** `4173.0` → `4173.0` MB (`-0.0%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.0596 | 13.3608 | 4.42% | 100.0% | - |
| refusal | 10 | 0.0234 | 1.5428 | 3.08% | 10.0% | - |
| citation | 10 | 0.0229 | 1.5474 | 2.84% | 100.0% | - |
| grammar | 10 | 0.0205 | 2.2195 | 2.81% | 60.0% | - |
| json | 10 | 0.0163 | 1.0769 | 3.16% | 100.0% | - |
| arithmetic | 10 | 0.0100 | 0.9689 | 1.60% | 10.0% | - |
