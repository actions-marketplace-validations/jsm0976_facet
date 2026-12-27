# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · INT8` | 1,760 | 0.0168 | 0.0581 | **0.92** | 1.76% (31) | 3329 MB (-28.6%) | 71.7% → 71.7% |
| `EXAONE-3.5-2.4B-Instruct · NF4` | 1,760 | 0.1023 | 0.5702 | **9.47** | 5.74% (101) | 2322 MB (-50.2%) | 71.7% → 70.0% |
| `EXAONE-3.5-7.8B-Instruct · NF4` | 1,674 | 0.0702 | 0.3296 | **9.70** | 2.93% (49) | 7018 MB (-29.9%) | 70.0% → 68.3% |
| `Qwen2.5-3B-Instruct · INT8` | 1,746 | 0.1801 | 0.7917 | **16.12** | 6.36% (111) | 3566 MB (-40.5%) | 63.3% → 60.0% |
| `Qwen2.5-3B-Instruct · NF4` | 1,746 | 0.3559 | 1.7169 | **16.12** | 11.11% (194) | 2226 MB (-62.9%) | 63.3% → 66.7% |
| `Qwen2.5-7B-Instruct · INT8` | 1,225 | 0.0549 | 0.1239 | **16.12** | 3.51% (43) | 8918 MB (-8.6%) | 68.3% → 70.0% |
| `Qwen2.5-7B-Instruct · NF4` | 1,225 | 0.1686 | 0.5382 | **16.12** | 7.67% (94) | 5614 MB (-42.4%) | 68.3% → 70.0% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · INT8` | `EXAONE-3.5-2.4B-Instruct · NF4` | `EXAONE-3.5-7.8B-Instruct · NF4` | `Qwen2.5-3B-Instruct · INT8` | `Qwen2.5-3B-Instruct · NF4` | `Qwen2.5-7B-Instruct · INT8` | `Qwen2.5-7B-Instruct · NF4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `refusal` | 0.0049 | 0.4395 | 0.0001 | 0.2374 | 0.8576 | 0.3319 | 0.3099 |
| `grammar` | 0.0371 | 0.2229 | 0.1234 | 0.5123 | 0.5651 | 0.0354 | 0.1620 |
| `arithmetic` | 0.0172 | 0.1550 | 0.0274 | 0.2310 | 0.4829 | 0.0687 | 0.2732 |
| `long_ctx` | 0.0174 | 0.1088 | 0.0853 | 0.1872 | 0.3435 | 0.0094 | 0.4217 |
| `citation` | 0.0213 | 0.1028 | 0.0897 | 0.1384 | 0.2915 | 0.0671 | 0.1798 |
| `json` | 0.0018 | 0.0111 | 0.0456 | 0.0731 | 0.1855 | 0.0091 | 0.0264 |

## Flip Taxonomy (623 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 366 | 58.7% |
| `byte_fallback_garble` | 101 | 16.2% |
| `korean_particle` | 58 | 9.3% |
| `digit_shift` | 54 | 8.7% |
| `markdown_format` | 14 | 2.2% |
| `leading_whitespace` | 14 | 2.2% |
| `eos_stop` | 9 | 1.4% |
| `numeric_punctuation` | 5 | 0.8% |
| `section_symbol` | 2 | 0.3% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`FP16 → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | `5` → `2` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | ` �` → ` 주` | `byte_fallback_garble` |
| `Qwen2.5-7B-Instruct · INT8` | `HA04` | `arithmetic` | **16.12** | `��` → `фе` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · INT8` | `HR09` | `refusal` | **15.99** | `<|im_end|>` → ` 확인` | `eos_stop` |
| `Qwen2.5-3B-Instruct · NF4` | `HR09` | `refusal` | **15.96** | `<|im_end|>` → ` 확인` | `eos_stop` |
| `Qwen2.5-3B-Instruct · INT8` | `HL01` | `long_ctx` | **15.25** | `롤` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `HL01` | `long_ctx` | **15.09** | `롤` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · INT8` | `HG05` | `grammar` | **14.44** | `<|im_end|>` → `라고` | `eos_stop` |
| `Qwen2.5-3B-Instruct · NF4` | `HA03` | `arithmetic` | **13.02** | `9` → `5` | `digit_shift` |
| `Qwen2.5-7B-Instruct · NF4` | `HL09` | `long_ctx` | **12.86** | `bl` → `해` | `lexical_other` |
| `Qwen2.5-3B-Instruct · NF4` | `HL05` | `long_ctx` | **12.74** | ` �` → `백` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `HG08` | `grammar` | **12.73** | `미` → `뒤` | `lexical_other` |
