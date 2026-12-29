# facet Diagnosis — Qwen2.5-3B Native llama.cpp KV q4_0

- **Severity:** **🚨 COLLAPSED**
- **Model:** `Qwen/Qwen2.5-3B-Instruct-GGUF` (`kv_f16` → `kv_q4_0`)
- **Mean / p95 / Max KL:** `3.3519` / `16.1181` / `16.12` nats
- **Top-1 Flip Rate:** `32.71%` (`35/107`)

## Findings

- Severe collapse detected: Mean KL `3.3519` nats and Top-1 flip rate `32.71%` (35/107).
- Most affected axis: `long_ctx` (Mean KL `3.3318`, Max KL `16.12`, Flip `32.71%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 3.3318 | 16.12 | 32.71% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 15 | 42.9% |
| `digit_shift` | 13 | 37.1% |
| `leading_whitespace` | 4 | 11.4% |
| `markdown_format` | 3 | 8.6% |

## Recommendations

### [P2] Inspect worst token flips in the interactive X-ray viewer

Drill down into specific prompt axes to decide between higher bit-width or targeted FP16 recovery.

```bash
facet xray baseline.jsonl candidate.jsonl --autoscore --out out/xray.html
```
