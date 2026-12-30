# facet Diagnosis — qwen3-1-7b en_v2 (nf4)

- **Severity:** **⚠️ DEGRADED**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Mean / p95 / Max KL:** `0.2422` / `1.2110` / `16.01` nats
- **Top-1 Flip Rate:** `10.73%` (`1505/14024`)

## Findings

- Noticeable degradation: Mean KL `0.2422` nats and Top-1 flip rate `10.73%` (1505/14024).
- Most affected axis: `long_ctx` (Mean KL `0.3847`, Max KL `16.00`, Flip `11.63%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.3847 | 16.00 | 11.63% |
| `refusal` | 0.2650 | 9.72 | 12.54% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 1460 | 97.0% |
| `digit_shift` | 23 | 1.5% |
| `leading_whitespace` | 17 | 1.1% |
| `markdown_format` | 3 | 0.2% |
| `section_symbol` | 2 | 0.1% |

## Recommendations

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model Qwen/Qwen3-1.7B --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```
