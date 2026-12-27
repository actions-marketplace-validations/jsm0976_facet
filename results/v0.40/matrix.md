# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · NF4+FIRST4-MID` | 1,760 | 0.0624 | 0.3033 | **4.34** | 4.26% (75) | 4220 MB (-9.5%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4+FIRST4` | 1,760 | 0.0776 | 0.4571 | **4.33** | 5.23% (92) | 3272 MB (-29.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4` | 1,760 | 0.1023 | 0.5702 | **9.47** | 5.74% (101) | 2322 MB (-50.2%) | 71.7% → 70.0% |
| `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | 1,746 | 0.2926 | 1.4566 | **15.95** | 9.97% (174) | 3096 MB (-48.3%) | - |
| `Qwen2.5-3B-Instruct · NF4+FIRST4` | 1,746 | 0.3230 | 1.5229 | **15.96** | 10.25% (179) | 2660 MB (-55.6%) | - |
| `Qwen2.5-3B-Instruct · NF4` | 1,746 | 0.3559 | 1.7169 | **16.12** | 11.11% (194) | 2226 MB (-62.9%) | 63.3% → 66.7% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · NF4+FIRST4-MID` | `EXAONE-3.5-2.4B-Instruct · NF4+FIRST4` | `EXAONE-3.5-2.4B-Instruct · NF4` | `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | `Qwen2.5-3B-Instruct · NF4+FIRST4` | `Qwen2.5-3B-Instruct · NF4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `refusal` | 0.1323 | 0.4800 | 0.4395 | 0.5758 | 0.7606 | 0.8576 |
| `grammar` | 0.1439 | 0.1514 | 0.2229 | 0.5785 | 0.5971 | 0.5651 |
| `arithmetic` | 0.0845 | 0.0950 | 0.1550 | 0.3146 | 0.2948 | 0.4829 |
| `long_ctx` | 0.0727 | 0.0900 | 0.1088 | 0.3485 | 0.3984 | 0.3435 |
| `citation` | 0.0578 | 0.0678 | 0.1028 | 0.1729 | 0.1798 | 0.2915 |
| `json` | 0.0032 | 0.0038 | 0.0111 | 0.1281 | 0.1429 | 0.1855 |

## Flip Taxonomy (815 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 500 | 61.3% |
| `byte_fallback_garble` | 120 | 14.7% |
| `korean_particle` | 65 | 8.0% |
| `digit_shift` | 56 | 6.9% |
| `markdown_format` | 34 | 4.2% |
| `eos_stop` | 19 | 2.3% |
| `leading_whitespace` | 16 | 2.0% |
| `numeric_punctuation` | 4 | 0.5% |
| `section_symbol` | 1 | 0.1% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | `5` → `2` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | ` �` → ` 주` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `HR09` | `refusal` | **15.96** | `<|im_end|>` → ` 확인` | `eos_stop` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4` | `HR09` | `refusal` | **15.96** | `<|im_end|>` → ` �` | `eos_stop` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | `HR09` | `refusal` | **15.95** | `<|im_end|>` → ` 확인` | `eos_stop` |
| `Qwen2.5-3B-Instruct · NF4` | `HL01` | `long_ctx` | **15.09** | `롤` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4` | `HL01` | `long_ctx` | **14.97** | `롤` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | `HL01` | `long_ctx` | **14.94** | `롤` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | `HL05` | `long_ctx` | **14.60** | `백` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `HA03` | `arithmetic` | **13.02** | `9` → `5` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4+FIRST4-LAST4` | `HL01` | `long_ctx` | **12.75** | ` �` → ` rollback` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · NF4` | `HL05` | `long_ctx` | **12.74** | ` �` → `백` | `byte_fallback_garble` |
