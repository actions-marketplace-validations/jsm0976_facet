# facet Diagnosis — qwen3-1-7b ko_v2 (int8)

- **Severity:** **🟡 MILD**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `int8`)
- **Mean / p95 / Max KL:** `0.0382` / `0.1226` / `16.12` nats
- **Top-1 Flip Rate:** `3.35%` (`487/14533`)

## Findings

- Mild quantization drift: Mean KL `0.0382` nats, Top-1 flip rate `3.35%`.
- Most affected axis: `long_ctx` (Mean KL `0.0556`, Max KL `16.12`, Flip `3.28%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.0556 | 16.12 | 3.28% |
| `refusal` | 0.0546 | 14.03 | 4.49% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 437 | 89.7% |
| `byte_fallback_garble` | 32 | 6.6% |
| `leading_whitespace` | 10 | 2.1% |
| `digit_shift` | 6 | 1.2% |
| `section_symbol` | 1 | 0.2% |
| `korean_particle` | 1 | 0.2% |

## Recommendations

### [P1] Guard hidden tail spikes on `long_ctx` (Max KL `16.12`)

Low Mean KL (`0.0382`) masks isolated cliff tokens up to `16.12` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl long_ctx=0.20
```
