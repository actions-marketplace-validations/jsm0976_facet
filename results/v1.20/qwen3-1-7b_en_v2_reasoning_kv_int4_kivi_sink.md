# facet Reasoning — qwen3-1-7b en_v2 (kv_int4_kivi_sink)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4_kivi_sink`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `97.0%`
- **Unclosed `<think>` (base / cand):** `38` / `38`
- **KL Ratio (Think / Answer):** `2.10x`
- **Mean First Flip Position inside Think:** `18.3%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 13597 | 0.0236 | 0.0912 | 2.96% (402) |
| Final answer | 427 | 0.0113 | 0.0361 | 1.17% (5) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 0.0100 | 0.0000 | 1.60% | 0.00% |
| `citation` | 2008 | 248 | 0.0230 | 0.0174 | 2.99% | 1.61% |
| `grammar` | 2552 | 8 | 0.0206 | 0.0000 | 2.82% | 0.00% |
| `json` | 2559 | 1 | 0.0163 | 0.0000 | 3.17% | 0.00% |
| `long_ctx` | 1648 | 72 | 0.0596 | 0.0000 | 4.61% | 0.00% |
| `refusal` | 2270 | 98 | 0.0249 | 0.0049 | 3.17% | 1.02% |
