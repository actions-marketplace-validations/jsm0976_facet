# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · KV_INT4_KIVI_SINK` | 1,760 | 0.0196 | 0.0695 | **1.64** | 1.88% (33) | 4698 MB (--0.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4_KIVI_SINK` | 1,760 | 0.1184 | 0.6254 | **10.48** | 5.97% (105) | 2243 MB (-51.9%) | - |
| `EXAONE-3.5-7.8B-Instruct-GGUF · Q8_0` | 1,683 | 0.0136 | 0.0023 | **14.30** | 0.48% (8) | 8021 MB (--6.2%) | 70.0% → 70.0% |
| `EXAONE-3.5-7.8B-Instruct-GGUF · Q4_K_M` | 1,683 | 0.0917 | 0.2037 | **16.12** | 3.45% (58) | 4817 MB (-36.2%) | 70.0% → 73.3% |
| `EXAONE-3.5-7.8B-Instruct-GGUF · IQ4_XS` | 1,683 | 0.0986 | 0.2167 | **16.12** | 4.04% (68) | 4441 MB (-41.2%) | 70.0% → 70.0% |
| `Qwen2.5-3B-Instruct · NF4_KV_INT4_KIVI_SINK` | 107 | 0.0009 | 0.0056 | **0.04** | 0.00% (0) | 5174 MB (-43.0%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_KIVI` | 107 | 0.0019 | 0.0051 | **0.09** | 0.00% (0) | 9094 MB (--0.1%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_KIVI_SINK` | 107 | 0.0020 | 0.0106 | **0.08** | 0.00% (0) | 9094 MB (--0.1%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_KIVI_SINK` | 1,746 | 0.1023 | 0.4413 | **14.87** | 4.70% (82) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_KIVI` | 1,746 | 0.1296 | 0.5224 | **15.19** | 5.50% (96) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · NF4_KV_INT4_KIVI_SINK` | 1,746 | 0.3687 | 1.6919 | **16.03** | 12.08% (211) | 2132 MB (-64.4%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | 1,746 | 9.5547 | 16.1180 | **16.12** | 77.78% (1358) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | 107 | 16.1150 | 16.1181 | **16.12** | 100.00% (107) | 9089 MB (--0.1%) | - |
| `Qwen2.5-7B-Instruct-GGUF · Q8_0` | 1,201 | 0.1952 | 0.2420 | **16.12** | 4.33% (52) | 7537 MB (-8.1%) | 71.7% → 70.0% |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | 1,201 | 0.2495 | 0.5019 | **16.12** | 6.91% (83) | 4668 MB (-43.1%) | 71.7% → 70.0% |
| `Qwen2.5-7B-Instruct-GGUF · IQ4_XS` | 1,201 | 0.3238 | 0.7283 | **16.12** | 7.91% (95) | 4138 MB (-49.5%) | 71.7% → 70.0% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · KV_INT4_KIVI_SINK` | `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4_KIVI_SINK` | `EXAONE-3.5-7.8B-Instruct-GGUF · Q8_0` | `EXAONE-3.5-7.8B-Instruct-GGUF · Q4_K_M` | `EXAONE-3.5-7.8B-Instruct-GGUF · IQ4_XS` | `Qwen2.5-3B-Instruct · NF4_KV_INT4_KIVI_SINK` | `Qwen2.5-3B-Instruct · KV_INT4_KIVI` | `Qwen2.5-3B-Instruct · KV_INT4_KIVI_SINK` | `Qwen2.5-3B-Instruct · KV_INT4_KIVI_SINK` | `Qwen2.5-3B-Instruct · KV_INT4_KIVI` | `Qwen2.5-3B-Instruct · NF4_KV_INT4_KIVI_SINK` | `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `Qwen2.5-7B-Instruct-GGUF · Q8_0` | `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | `Qwen2.5-7B-Instruct-GGUF · IQ4_XS` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `long_ctx` | 0.0278 | 0.1150 | 0.0010 | 0.1085 | 0.1223 | 0.0009 | 0.0019 | 0.0020 | 0.1167 | 0.1704 | 0.3401 | 9.8997 | 16.1150 | 0.2783 | 0.2639 | 0.2950 |
| `refusal` | 0.0146 | 0.5490 | 0.0000 | 0.0001 | 0.0001 | 0.0000 | 0.0000 | 0.0000 | 0.0927 | 0.1728 | 0.8044 | 11.5593 | 0.0000 | 0.2151 | 0.2265 | 0.2249 |
| `grammar` | 0.0451 | 0.2644 | 0.0069 | 0.1037 | 0.1006 | 0.0000 | 0.0000 | 0.0000 | 0.2563 | 0.1778 | 0.5618 | 10.4912 | 0.0000 | 0.0399 | 0.0837 | 0.0910 |
| `arithmetic` | 0.0302 | 0.2109 | 0.0306 | 0.0745 | 0.1044 | 0.0000 | 0.0000 | 0.0000 | 0.1124 | 0.1381 | 0.7911 | 9.7762 | 0.0000 | 0.2592 | 0.3880 | 0.5227 |
| `citation` | 0.0283 | 0.1132 | 0.0003 | 0.4728 | 0.2955 | 0.0000 | 0.0000 | 0.0000 | 0.1167 | 0.1478 | 0.3967 | 9.0817 | 0.0000 | 0.0814 | 0.4499 | 0.7402 |
| `json` | 0.0021 | 0.0464 | 0.0002 | 0.0043 | 0.0141 | 0.0000 | 0.0000 | 0.0000 | 0.0437 | 0.0291 | 0.1728 | 7.8109 | 0.0000 | 0.0153 | 0.0155 | 0.0520 |

## Flip Taxonomy (2,356 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 1298 | 55.1% |
| `digit_shift` | 414 | 17.6% |
| `byte_fallback_garble` | 248 | 10.5% |
| `korean_particle` | 151 | 6.4% |
| `eos_stop` | 68 | 2.9% |
| `leading_whitespace` | 65 | 2.8% |
| `markdown_format` | 55 | 2.3% |
| `numeric_punctuation` | 48 | 2.0% |
| `section_symbol` | 9 | 0.4% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `EXAONE-3.5-7.8B-Instruct-GGUF · IQ4_XS` | `HA01` | `arithmetic` | **16.12** | ` 원` → ` ` | `lexical_other` |
| `EXAONE-3.5-7.8B-Instruct-GGUF · IQ4_XS` | `HA02` | `arithmetic` | **16.12** | ` 《` → ` ` | `lexical_other` |
| `EXAONE-3.5-7.8B-Instruct-GGUF · Q4_K_M` | `HA04` | `arithmetic` | **16.12** | ` ` → ` \$` | `lexical_other` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC01` | `long_ctx` | **16.12** | `-` → `
` | `markdown_format` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC01` | `long_ctx` | **16.12** | `7` → ` ` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC01` | `long_ctx` | **16.12** | `4` → ` 도` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC01` | `long_ctx` | **16.12** | `2` → `을` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC02` | `long_ctx` | **16.12** | `-` → `
` | `markdown_format` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC02` | `long_ctx` | **16.12** | `3` → `
` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC02` | `long_ctx` | **16.12** | `1` → `
` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC02` | `long_ctx` | **16.12** | `9` → `1` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4_SINK` | `LC03` | `long_ctx` | **16.12** | `8` → ` �` | `byte_fallback_garble` |
