# facet Diagnosis — llama-3-2-3b v2 (int8)

- **Severity:** **🟡 MILD**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `int8`)
- **Mean / p95 / Max KL:** `0.0479` / `0.1875` / `11.13` nats
- **Top-1 Flip Rate:** `3.12%` (`45/1440`)

## Findings

- Mild quantization drift: Mean KL `0.0479` nats, Top-1 flip rate `3.12%`.
- Most affected axis: `citation` (Mean KL `0.7483`, Max KL `11.13`, Flip `4.08%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `citation` | 0.7483 | 11.13 | 4.08% |
| `arithmetic` | 0.1560 | 2.66 | 3.31% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 24 | 53.3% |
| `byte_fallback_garble` | 7 | 15.6% |
| `digit_shift` | 6 | 13.3% |
| `korean_particle` | 5 | 11.1% |
| `eos_stop` | 2 | 4.4% |
| `leading_whitespace` | 1 | 2.2% |

## Recommendations

### [P1] Guard hidden tail spikes on `citation` (Max KL `11.13`)

Low Mean KL (`0.0479`) masks isolated cliff tokens up to `11.13` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl citation=0.20
```

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `15.6%`, korean_particle `11.1%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
