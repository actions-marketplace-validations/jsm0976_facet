# facet Reasoning — qwen3-1-7b code_v1 (nf4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Prompts w/ `<think>`:** 30/30 · **Think Token Share:** `100.0%`
- **Unclosed `<think>` (base / cand):** `30` / `30`
- **Mean First Flip Position inside Think:** `8.3%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 7680 | 0.2837 | 1.5363 | 11.32% (869) |
| Final answer | 0 | 0.0000 | 0.0000 | 0.00% (0) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `code` | 7680 | 0 | 0.2837 | 0.0000 | 11.32% | 0.00% |
