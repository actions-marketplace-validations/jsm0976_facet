# facet Diagnosis — qwen3-1-7b ko_v2 (nf4)

- **Severity:** **⚠️ DEGRADED**
- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`)
- **Mean / p95 / Max KL:** `0.2708` / `1.3090` / `16.12` nats
- **Top-1 Flip Rate:** `10.39%` (`1510/14533`)

## Findings

- Noticeable degradation: Mean KL `0.2708` nats and Top-1 flip rate `10.39%` (1510/14533).
- Most affected axis: `refusal` (Mean KL `0.4203`, Max KL `15.36`, Flip `13.73%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `refusal` | 0.4203 | 15.36 | 13.73% |
| `citation` | 0.2821 | 16.12 | 11.34% |

## Top Flip Patterns

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 1369 | 90.7% |
| `byte_fallback_garble` | 73 | 4.8% |
| `leading_whitespace` | 32 | 2.1% |
| `digit_shift` | 20 | 1.3% |
| `section_symbol` | 11 | 0.7% |
| `korean_particle` | 5 | 0.3% |

## Recommendations

### [P1] Apply projection-level mixed precision (`--keep-fp16`)

Keeping only high-sensitivity projections (`down_proj`, `o_proj`, or `attn` pairs) in FP16 recovers most of the KL drop at a fraction of full-block VRAM overhead.

```bash
facet layer-scan --model Qwen/Qwen3-1.7B --baseline base.jsonl --preset projections --precision nf4 --json-out out/proj_scan.json && facet recommend out/proj_scan.json --budget-mb 500
```
