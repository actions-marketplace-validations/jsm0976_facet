# facet Diagnosis — qwen3-1-7b ko_v2 (kv_int4_kivi_sink)

- **Severity:** **🟡 MILD**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `kv_int4_kivi_sink`)
- **Mean / p95 / Max KL:** `0.0415` / `0.1202` / `16.12` nats
- **Top-1 Flip Rate:** `3.21%` (`466/14533`)

## Findings

- Mild quantization drift: Mean KL `0.0415` nats, Top-1 flip rate `3.21%`.
- Most affected axis: `long_ctx` (Mean KL `0.0707`, Max KL `16.12`, Flip `3.40%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.0707 | 16.12 | 3.40% |
| `refusal` | 0.0546 | 5.99 | 4.28% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 419 | 89.9% |
| `byte_fallback_garble` | 38 | 8.2% |
| `digit_shift` | 3 | 0.6% |
| `section_symbol` | 3 | 0.6% |
| `leading_whitespace` | 2 | 0.4% |
| `markdown_format` | 1 | 0.2% |

## Recommendations

### [P1] Guard hidden tail spikes on `long_ctx` (Max KL `16.12`)

Low Mean KL (`0.0415`) masks isolated cliff tokens up to `16.12` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl long_ctx=0.20
```
