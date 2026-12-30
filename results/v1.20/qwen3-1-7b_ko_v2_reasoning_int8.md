# facet Reasoning — qwen3-1-7b ko_v2 (int8)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `int8`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `98.6%`
- **Unclosed `<think>` (base / cand):** `42` / `42`
- **KL Ratio (Think / Answer):** `43.11x`
- **Mean First Flip Position inside Think:** `13.4%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 14326 | 0.0387 | 0.1247 | 3.39% (486) |
| Final answer | 207 | 0.0009 | 0.0001 | 0.48% (1) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 0.0138 | 0.0000 | 1.76% | 0.00% |
| `citation` | 2455 | 24 | 0.0431 | 0.0000 | 3.54% | 0.00% |
| `grammar` | 2560 | 0 | 0.0448 | 0.0000 | 4.38% | 0.00% |
| `json` | 2307 | 129 | 0.0212 | 0.0014 | 3.08% | 0.78% |
| `long_ctx` | 2560 | 0 | 0.0556 | 0.0000 | 3.28% | 0.00% |
| `refusal` | 1884 | 54 | 0.0572 | 0.0000 | 4.62% | 0.00% |
