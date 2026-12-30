# facet Diagnosis — qwen3-1-7b en_v2 (kv_int4_kivi_sink)

- **Severity:** **🟡 MILD**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4_kivi_sink`)
- **Mean / p95 / Max KL:** `0.0232` / `0.0901` / `13.36` nats
- **Top-1 Flip Rate:** `2.90%` (`407/14024`)

## Findings

- Mild quantization drift: Mean KL `0.0232` nats, Top-1 flip rate `2.90%`.
- Most affected axis: `long_ctx` (Mean KL `0.0596`, Max KL `13.36`, Flip `4.42%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.0596 | 13.36 | 4.42% |
| `refusal` | 0.0234 | 1.54 | 3.08% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 399 | 98.0% |
| `digit_shift` | 3 | 0.7% |
| `leading_whitespace` | 3 | 0.7% |
| `section_symbol` | 1 | 0.2% |
| `markdown_format` | 1 | 0.2% |

## Recommendations

### [P1] Guard hidden tail spikes on `long_ctx` (Max KL `13.36`)

Low Mean KL (`0.0232`) masks isolated cliff tokens up to `13.36` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl long_ctx=0.20
```
