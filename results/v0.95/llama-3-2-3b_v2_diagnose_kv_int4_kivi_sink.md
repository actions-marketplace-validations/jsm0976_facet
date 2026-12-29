# facet Diagnosis — llama-3-2-3b v2 (kv_int4_kivi_sink)

- **Severity:** **🟡 MILD**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `kv_int4_kivi_sink`)
- **Mean / p95 / Max KL:** `0.0300` / `0.1333` / `8.97` nats
- **Top-1 Flip Rate:** `2.22%` (`32/1440`)

## Findings

- Mild quantization drift: Mean KL `0.0300` nats, Top-1 flip rate `2.22%`.
- Most affected axis: `arithmetic` (Mean KL `0.0808`, Max KL `1.29`, Flip `1.95%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `arithmetic` | 0.0808 | 1.29 | 1.95% |
| `long_ctx` | 0.0552 | 8.97 | 3.79% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 17 | 53.1% |
| `digit_shift` | 6 | 18.8% |
| `korean_particle` | 4 | 12.5% |
| `byte_fallback_garble` | 3 | 9.4% |
| `leading_whitespace` | 1 | 3.1% |
| `eos_stop` | 1 | 3.1% |

## Recommendations

### [P1] Guard hidden tail spikes on `arithmetic` (Max KL `8.97`)

Low Mean KL (`0.0300`) masks isolated cliff tokens up to `8.97` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl arithmetic=0.20
```

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `9.4%`, korean_particle `12.5%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
