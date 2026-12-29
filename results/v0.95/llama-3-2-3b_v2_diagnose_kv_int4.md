# facet Diagnosis — llama-3-2-3b v2 (kv_int4)

- **Severity:** **⚠️ DEGRADED**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `kv_int4`)
- **Mean / p95 / Max KL:** `0.0980` / `0.4831` / `5.77` nats
- **Top-1 Flip Rate:** `5.35%` (`77/1440`)

## Findings

- Noticeable degradation: Mean KL `0.0980` nats and Top-1 flip rate `5.35%` (77/1440).
- Most affected axis: `long_ctx` (Mean KL `0.1886`, Max KL `5.77`, Flip `7.07%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.1886 | 5.77 | 7.07% |
| `grammar` | 0.1523 | 1.44 | 9.01% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 43 | 55.8% |
| `digit_shift` | 13 | 16.9% |
| `korean_particle` | 8 | 10.4% |
| `byte_fallback_garble` | 7 | 9.1% |
| `eos_stop` | 3 | 3.9% |
| `leading_whitespace` | 2 | 2.6% |

## Recommendations

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `9.1%`, korean_particle `10.4%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
