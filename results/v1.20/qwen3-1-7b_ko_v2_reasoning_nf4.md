# facet Reasoning — qwen3-1-7b ko_v2 (nf4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Prompts w/ `<think>`:** 60/60 · **Think Token Share:** `98.6%`
- **Unclosed `<think>` (base / cand):** `42` / `42`
- **KL Ratio (Think / Answer):** `122.29x`
- **Mean First Flip Position inside Think:** `6.0%` into `<think>`

| Segment | Tokens | Mean KL | p95 KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: | ---: |
| `<think>` (reasoning) | 14326 | 0.2747 | 1.3210 | 10.53% (1509) |
| Final answer | 207 | 0.0022 | 0.0050 | 0.48% (1) |

## Breakdown by Category

| Category | Think Tokens | Answer Tokens | Think Mean KL | Answer Mean KL | Think Flip | Answer Flip |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arithmetic` | 2560 | 0 | 0.1504 | 0.0000 | 7.30% | 0.00% |
| `citation` | 2455 | 24 | 0.2840 | 0.0010 | 11.45% | 0.00% |
| `grammar` | 2560 | 0 | 0.2782 | 0.0000 | 11.88% | 0.00% |
| `json` | 2307 | 129 | 0.2943 | 0.0027 | 11.36% | 0.78% |
| `long_ctx` | 2560 | 0 | 0.2663 | 0.0000 | 8.16% | 0.00% |
| `refusal` | 1884 | 54 | 0.4140 | 0.0016 | 14.12% | 0.00% |
