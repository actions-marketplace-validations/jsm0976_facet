# facet Diagnosis — qwen3-1-7b code_v1 (nf4)

- **Severity:** **⚠️ DEGRADED**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Mean / p95 / Max KL:** `0.2837` / `1.5363` / `16.11` nats
- **Top-1 Flip Rate:** `11.32%` (`869/7680`)

## Findings

- Noticeable degradation: Mean KL `0.2837` nats and Top-1 flip rate `11.32%` (869/7680).
- Most affected axis: `code` (Mean KL `0.2837`, Max KL `16.11`, Flip `11.32%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `code` | 0.2837 | 16.11 | 11.32% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 853 | 98.2% |
| `leading_whitespace` | 11 | 1.3% |
| `digit_shift` | 5 | 0.6% |

## Recommendations

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model Qwen/Qwen3-1.7B --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```
