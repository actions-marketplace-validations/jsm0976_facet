# facet Reasoning — qwen3-1-7b ko_v2 (kv_int4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `98.6%`
- **Unclosed `<think>` (base / cand):** `42` / `42`
- **KL Ratio (Think / Answer):** `0.88x`
- **Mean First Flip Position inside Think:** `0.0%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 14326 | 12.6111 | 16.1181 | 92.55% (13259) |
| Final answer | 207 | 14.2977 | 16.1181 | 94.20% (195) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 10.8181 | 0.0000 | 86.60% | 0.00% |
| `citation` | 2455 | 24 | 12.7649 | 14.1905 | 92.79% | 91.67% |
| `grammar` | 2560 | 0 | 12.4593 | 0.0000 | 92.42% | 0.00% |
| `json` | 2307 | 129 | 12.7779 | 13.6640 | 93.24% | 92.25% |
| `long_ctx` | 2560 | 0 | 13.9632 | 0.0000 | 96.80% | 0.00% |
| `refusal` | 1884 | 54 | 13.0115 | 15.8591 | 93.90% | 100.00% |
