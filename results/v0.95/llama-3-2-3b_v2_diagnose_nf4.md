# facet Diagnosis — llama-3-2-3b v2 (nf4)

- **Severity:** **⚠️ DEGRADED**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `nf4`)
- **Mean / p95 / Max KL:** `0.1343` / `0.6583` / `9.94` nats
- **Top-1 Flip Rate:** `6.25%` (`90/1440`)

## Findings

- Noticeable degradation: Mean KL `0.1343` nats and Top-1 flip rate `6.25%` (90/1440).
- Most affected axis: `citation` (Mean KL `0.6975`, Max KL `9.94`, Flip `4.76%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `citation` | 0.6975 | 9.94 | 4.76% |
| `grammar` | 0.4012 | 3.08 | 18.02% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 45 | 50.0% |
| `digit_shift` | 14 | 15.6% |
| `korean_particle` | 11 | 12.2% |
| `byte_fallback_garble` | 9 | 10.0% |
| `eos_stop` | 6 | 6.7% |
| `leading_whitespace` | 3 | 3.3% |

## Recommendations

### [P1] Guard hidden tail spikes on `citation` (Max KL `9.94`)

Low Mean KL (`0.1343`) masks isolated cliff tokens up to `9.94` nats. Inspect the token diff in `facet xray` and add an axis-level CI gate.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.10 --max-axis-kl citation=0.20
```

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model unsloth/Llama-3.2-3B-Instruct --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `10.0%`, korean_particle `12.2%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
