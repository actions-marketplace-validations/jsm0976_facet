# facet Reasoning — qwen3-1-7b ko_v2 (kv_int4_kivi_sink)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4_kivi_sink`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `98.6%`
- **Unclosed `<think>` (base / cand):** `42` / `42`
- **KL Ratio (Think / Answer):** `157.00x`
- **Mean First Flip Position inside Think:** `12.4%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 14326 | 0.0421 | 0.1219 | 3.25% (465) |
| Final answer | 207 | 0.0003 | 0.0001 | 0.48% (1) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 0.0121 | 0.0000 | 1.84% | 0.00% |
| `citation` | 2455 | 24 | 0.0543 | 0.0000 | 3.42% | 0.00% |
| `grammar` | 2560 | 0 | 0.0403 | 0.0000 | 4.02% | 0.00% |
| `json` | 2307 | 129 | 0.0235 | 0.0004 | 2.64% | 0.78% |
| `long_ctx` | 2560 | 0 | 0.0707 | 0.0000 | 3.40% | 0.00% |
| `refusal` | 1884 | 54 | 0.0536 | 0.0000 | 4.41% | 0.00% |
