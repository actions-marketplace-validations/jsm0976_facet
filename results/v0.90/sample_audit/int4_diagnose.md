# facet Diagnosis — int4

- **Severity:** **⚠️ DEGRADED**
- **Model:** `preview-synthetic-3b` (`fp16` → `int4`)
- **Mean / p95 / Max KL:** `0.1053` / `0.7378` / `0.91` nats
- **Top-1 Flip Rate:** `12.90%` (`4/31`)

## Findings

- Noticeable degradation: Mean KL `0.1053` nats and Top-1 flip rate `12.90%` (4/31).
- Most affected axis: `refusal` (Mean KL `0.3384`, Max KL `0.91`, Flip `33.33%`).
- Free-gen accuracy shift: `100.0%` → `33.3%` (drop `+66.67 pp`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `refusal` | 0.3384 | 0.91 | 33.33% |
| `arithmetic` | 0.1286 | 0.74 | 16.67% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `digit_shift` | 2 | 50.0% |
| `lexical_other` | 2 | 50.0% |

## Recommendations

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model preview-synthetic-3b --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```
