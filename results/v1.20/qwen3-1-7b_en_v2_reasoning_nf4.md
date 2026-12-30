# facet Reasoning — qwen3-1-7b en_v2 (nf4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `97.0%`
- **Unclosed `<think>` (base / cand):** `38` / `38`
- **KL Ratio (Think / Answer):** `2.51x`
- **Mean First Flip Position inside Think:** `8.6%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 13597 | 0.2468 | 1.2297 | 10.92% (1485) |
| Final answer | 427 | 0.0983 | 0.6638 | 4.68% (20) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 0.1201 | 0.0000 | 7.42% | 0.00% |
| `citation` | 2008 | 248 | 0.2658 | 0.1301 | 10.91% | 5.24% |
| `grammar` | 2552 | 8 | 0.2538 | 0.0000 | 12.03% | 0.00% |
| `json` | 2559 | 1 | 0.2288 | 0.0000 | 10.90% | 0.00% |
| `long_ctx` | 1648 | 72 | 0.4013 | 0.0000 | 12.14% | 0.00% |
| `refusal` | 2270 | 98 | 0.2730 | 0.0990 | 12.78% | 7.14% |
