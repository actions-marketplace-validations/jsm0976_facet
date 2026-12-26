# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · INT8` | 3,229 | 0.0234 | 0.0855 | **2.35** | 2.38% (77) | 3266 MB (-29.7%) | 77.8% → 78.9% |
| `EXAONE-3.5-2.4B-Instruct · NF4` | 3,229 | 0.1526 | 0.6961 | **13.97** | 6.26% (202) | 2261 MB (-51.3%) | 77.8% → 78.9% |
| `Qwen2.5-3B-Instruct · INT8` | 4,056 | 0.1447 | 0.6927 | **12.25** | 6.93% (281) | 3530 MB (-40.9%) | 74.4% → 68.9% |
| `Qwen2.5-3B-Instruct · NF4` | 4,056 | 0.3425 | 1.6297 | **16.05** | 10.80% (438) | 2192 MB (-63.3%) | 74.4% → 73.3% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · INT8` | `EXAONE-3.5-2.4B-Instruct · NF4` | `Qwen2.5-3B-Instruct · INT8` | `Qwen2.5-3B-Instruct · NF4` |
| --- | ---: | ---: | ---: | ---: |
| `arithmetic` | 0.0917 | 0.4513 | 0.2519 | 0.8088 |
| `citation` | 0.0145 | 0.5102 | 0.1538 | 0.4313 |
| `grammar` | 0.0442 | 0.1969 | 0.1551 | 0.3396 |
| `long_ctx` | 0.0254 | 0.2202 | 0.1346 | 0.3138 |
| `json` | 0.0007 | 0.0052 | 0.0568 | 0.1381 |
| `refusal` | 0.0040 | 0.0817 | 0.0306 | 0.1306 |

## Flip Taxonomy (998 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 590 | 59.1% |
| `korean_particle` | 116 | 11.6% |
| `digit_shift` | 111 | 11.1% |
| `byte_fallback_garble` | 110 | 11.0% |
| `markdown_format` | 32 | 3.2% |
| `section_symbol` | 13 | 1.3% |
| `eos_stop` | 12 | 1.2% |
| `leading_whitespace` | 8 | 0.8% |
| `numeric_punctuation` | 6 | 0.6% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`FP16 → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct · NF4` | `AR04` | `arithmetic` | **16.05** | `,` → `6` | `numeric_punctuation` |
| `Qwen2.5-3B-Instruct · NF4` | `AR07` | `arithmetic` | **15.85** | `9` → `2` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4` | `GR22` | `grammar` | **15.69** | `어` → `금` | `lexical_other` |
| `Qwen2.5-3B-Instruct · NF4` | `AR03` | `arithmetic` | **14.71** | `3` → `1` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4` | `CI06` | `citation` | **14.48** | ` �` → `근` | `byte_fallback_garble` |
| `EXAONE-3.5-2.4B-Instruct · NF4` | `CI11` | `citation` | **13.97** | `§` → `**` | `section_symbol` |
| `EXAONE-3.5-2.4B-Instruct · NF4` | `CI02` | `citation` | **13.51** | `§` → `보관` | `section_symbol` |
| `Qwen2.5-3B-Instruct · NF4` | `GR22` | `grammar` | **12.86** | `야` → `'` | `lexical_other` |
| `Qwen2.5-3B-Instruct · NF4` | `LC25` | `long_ctx` | **12.62** | ` �` → `업` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `LC24` | `long_ctx` | **12.33** | `드리` → `진` | `lexical_other` |
| `Qwen2.5-3B-Instruct · INT8` | `GR10` | `grammar` | **12.25** | ` �` → `학교` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · INT8` | `LC13` | `long_ctx` | **12.25** | ` �` → `의` | `byte_fallback_garble` |
