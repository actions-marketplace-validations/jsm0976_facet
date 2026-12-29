# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `preview-synthetic-3b · INT4` | 31 | 0.1053 | 0.7378 | **0.91** | 12.90% (4) | 2680 MB (-58.3%) | - |

## Axis Mean KL Heatmap (nats)

| Axis | `preview-synthetic-3b · INT4` |
| --- | ---: |
| `refusal` | 0.3384 |
| `arithmetic` | 0.1286 |
| `json` | 0.1234 |
| `citation` | 0.0969 |
| `grammar` | 0.0202 |
| `long_ctx` | 0.0088 |

## Flip Taxonomy (4 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `digit_shift` | 2 | 50.0% |
| `lexical_other` | 2 | 50.0% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `preview-synthetic-3b · INT4` | `RF01` | `refusal` | **0.91** | `확인` → `부산` | `lexical_other` |
| `preview-synthetic-3b · INT4` | `AR01` | `arithmetic` | **0.74** | ` 8` → ` 10` | `digit_shift` |
| `preview-synthetic-3b · INT4` | `JS01` | `json` | **0.63** | `1500,` → `"1500",` | `lexical_other` |
| `preview-synthetic-3b · INT4` | `CI01` | `citation` | **0.54** | `4` → `5` | `digit_shift` |
