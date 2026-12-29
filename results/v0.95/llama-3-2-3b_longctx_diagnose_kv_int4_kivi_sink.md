# facet Diagnosis — llama-3-2-3b longctx (kv_int4_kivi_sink)

- **Severity:** **✅ HEALTHY**
- **Model:** `unsloth/Llama-3.2-3B-Instruct` (`fp16` → `kv_int4_kivi_sink`)
- **Mean / p95 / Max KL:** `0.0116` / `0.0298` / `0.73` nats
- **Top-1 Flip Rate:** `0.00%` (`0/90`)

## Findings

- Healthy quantization fidelity: Mean KL `0.0116` nats and Top-1 flip rate `0.00%`.
- Most affected axis: `long_ctx` (Mean KL `0.0054`, Max KL `0.73`, Flip `0.00%`).

## Worst Axes

| Axis | Mean KL | Max KL | Top-1 Flip Rate |
| --- | ---: | ---: | ---: |
| `long_ctx` | 0.0054 | 0.73 | 0.00% |

## Recommendations

### [P2] Lock in this baseline with a CI regression gate

Divergence and flip rate are well within safe deployment thresholds.

```bash
facet gate baseline.jsonl candidate.jsonl --max-mean-kl 0.05 --max-flip-rate 0.02
```
