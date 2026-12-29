# facet Diagnosis — Qwen2.5-3B 60q v2 NF4

- **Severity:** **⚠️ DEGRADED**
- **Model:** `Qwen/Qwen2.5-3B-Instruct` (`fp16` → `nf4`)
- **Mean / p95 / Max KL:** `0.3559` / `1.7169` / `16.12` nats
- **Top-1 Flip Rate:** `11.11%` (`194/1746`)

## Findings

- Noticeable degradation: Mean KL `0.3559` nats and Top-1 flip rate `11.11%` (194/1746).
- Most affected axis: `refusal` (Mean KL `0.8576`, Max KL `15.96`, Flip `18.25%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `refusal` | 0.8576 | 15.96 | 18.25% |
| `grammar` | 0.5651 | 12.73 | 13.68% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 106 | 54.6% |
| `byte_fallback_garble` | 41 | 21.1% |
| `digit_shift` | 18 | 9.3% |
| `korean_particle` | 18 | 9.3% |
| `leading_whitespace` | 5 | 2.6% |
| `eos_stop` | 5 | 2.6% |

## Recommendations

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model Qwen/Qwen2.5-3B-Instruct --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```

### [P1] Calibrate with balanced KO+EN prompts (`calib_ko_en`)

Korean morphology/byte-fallback errors are elevated (byte_fallback `21.1%`, korean_particle `9.3%`). Use `calib_ko_en` with AWQ MSE grid search or `llama-imatrix`.

```bash
facet suites --path calib_ko_en
```
