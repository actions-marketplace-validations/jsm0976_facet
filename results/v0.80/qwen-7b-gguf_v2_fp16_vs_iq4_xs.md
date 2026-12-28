# facet compare: `fp16` → `iq4_xs` (Qwen/Qwen2.5-7B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1201
- **Mean / p95 / Max KL:** `0.3238` / `0.7283` / `16.1181` nats
- **Top-1 Flip Rate:** `7.91%` (`95/1201`)
- **Throughput:** `6.25` → `45.17` tok/s (`7.23x`) · **VRAM:** `8200.0` → `4138.0` MB (`-49.5%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| citation | 10 | 0.7402 | 15.0552 | 7.69% | 70.0% | - |
| arithmetic | 10 | 0.5227 | 16.1181 | 8.16% | 30.0% | - |
| long_ctx | 10 | 0.2950 | 15.1570 | 10.00% | 100.0% | - |
| refusal | 10 | 0.2249 | 10.9275 | 12.00% | 100.0% | - |
| grammar | 10 | 0.0910 | 7.7284 | 11.18% | 40.0% | - |
| json | 10 | 0.0520 | 3.7321 | 3.21% | 90.0% | - |
