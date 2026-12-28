# facet compare: `bf16` → `q8_0` (LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF)

- **Shared prompts:** 60 · **Aligned tokens:** 1683
- **Mean / p95 / Max KL:** `0.0136` / `0.0023` / `14.3047` nats
- **Top-1 Flip Rate:** `0.48%` (`8/1683`)
- **Throughput:** `5.18` → `29.32` tok/s (`5.66x`) · **VRAM:** `7551.0` → `8021.0` MB (`--6.2%`)

## Breakdown by Category

| Category | n | Mean KL | Max KL | Top-1 Flip Rate | Base Acc | Cand Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| arithmetic | 10 | 0.0306 | 14.3047 | 0.86% | 0.0% | - |
| grammar | 10 | 0.0069 | 1.0470 | 0.37% | 40.0% | - |
| long_ctx | 10 | 0.0010 | 0.1007 | 0.28% | 100.0% | - |
| citation | 10 | 0.0003 | 0.0748 | 0.00% | 100.0% | - |
| json | 10 | 0.0002 | 0.0166 | 0.32% | 80.0% | - |
| refusal | 10 | 0.0000 | 0.0000 | 0.00% | 100.0% | - |
