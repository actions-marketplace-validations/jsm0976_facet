# facet Diagnosis — qwen3-1-7b ko_v2 (kv_int4)

- **Severity:** **🚨 COLLAPSED**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4`)
- **Mean / p95 / Max KL:** `12.6351` / `16.1181` / `16.12` nats
- **Top-1 Flip Rate:** `92.58%` (`13454/14533`)

## Findings

- Severe collapse detected: Mean KL `12.6351` nats and Top-1 flip rate `92.58%` (13454/14533).
- Most affected axis: `long_ctx` (Mean KL `13.9632`, Max KL `16.12`, Flip `96.80%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 13.9632 | 16.12 | 96.80% |
| `refusal` | 13.1027 | 16.12 | 94.07% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 10509 | 78.1% |
| `digit_shift` | 2181 | 16.2% |
| `byte_fallback_garble` | 311 | 2.3% |
| `leading_whitespace` | 199 | 1.5% |
| `korean_particle` | 138 | 1.0% |
| `section_symbol` | 82 | 0.6% |

## Recommendations

### [P0] Switch KV-cache from per-token INT4 to KIVI per-channel Key quantization

Key magnitude outlier channels destroy naive per-token 4-bit KV bins; per-channel Key quantization (group_size=32) with optional 4 sink tokens eliminates the collapse.

```bash
facet run-hf --model Qwen/Qwen3-1.7B --prompts ko_longctx --precision fp16 --kv-cache int4_kivi_sink --teacher-forcing-from base.jsonl --out out/kv_kivi_tf.jsonl
```
