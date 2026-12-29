# facet Diagnosis — llama-3-2-3b longctx (kv_int4)

- **Severity:** **🟡 MILD**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `kv_int4`)
- **Mean / p95 / Max KL:** `0.0312` / `0.2182` / `0.94` nats
- **Top-1 Flip Rate:** `2.22%` (`2/90`)

## Findings

- Mild quantization drift: Mean KL `0.0312` nats, Top-1 flip rate `2.22%`.
- Most affected axis: `long_ctx` (Mean KL `0.0187`, Max KL `0.94`, Flip `2.22%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.0187 | 0.94 | 2.22% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 1 | 50.0% |
| `korean_particle` | 1 | 50.0% |

## Recommendations

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `0.0%`, korean_particle `50.0%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
