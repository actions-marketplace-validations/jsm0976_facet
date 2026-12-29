# facet Diagnosis — Qwen2.5-3B Long-Ctx INT4 KV Collapse

- **Severity:** **🚨 COLLAPSED**
- **Model:** `Qwen/Qwen2.5-3B-Instruct` (`fp16` → `kv_int4`)
- **Mean / p95 / Max KL:** `15.8555` / `16.1181` / `16.12` nats
- **Top-1 Flip Rate:** `100.00%` (`107/107`)

## Findings

- Severe collapse detected: Mean KL `15.8555` nats and Top-1 flip rate `100.00%` (107/107).
- Most affected axis: `long_ctx` (Mean KL `15.8333`, Max KL `16.12`, Flip `100.00%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 15.8333 | 16.12 | 100.00% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `digit_shift` | 53 | 49.5% |
| `eos_stop` | 18 | 16.8% |
| `lexical_other` | 17 | 15.9% |
| `markdown_format` | 16 | 14.9% |
| `byte_fallback_garble` | 3 | 2.8% |

## Recommendations

### [P0] Switch KV-cache from per-token INT4 to KIVI per-channel Key quantization

Key magnitude outlier channels destroy naive per-token 4-bit KV bins; per-channel Key quantization (group_size=32) with optional 4 sink tokens eliminates the collapse.

```bash
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts ko_longctx --precision fp16 --kv-cache int4_kivi_sink --teacher-forcing-from base.jsonl --out out/kv_kivi_tf.jsonl
```
