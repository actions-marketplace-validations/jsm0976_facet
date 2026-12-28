# facet compare: `fp16` → `q8_0` (Qwen/Qwen2.5-7B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1201
- **Mean / p95 / Max KL:** `0.1952` / `0.2420` / `16.1181` nats
- **Top-1 Flip Rate:** `4.33%` (`52/1201`)
- **Throughput:** `6.25` → `30.13` tok/s (`4.82x`) · **VRAM:** `8200.0` → `7537.0` MB (`-8.1%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long_ctx | 10 | 0.2783 | 14.9933 | 5.88% | 100.0% | - |
| arithmetic | 10 | 0.2592 | 16.1181 | 5.05% | 30.0% | - |
| refusal | 10 | 0.2151 | 10.7230 | 4.00% | 100.0% | - |
| citation | 10 | 0.0814 | 1.5794 | 4.62% | 70.0% | - |
| grammar | 10 | 0.0399 | 2.4586 | 5.26% | 40.0% | - |
| json | 10 | 0.0153 | 1.2668 | 1.20% | 90.0% | - |
