# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · KV_INT8` | 1,760 | 0.0015 | 0.0015 | **0.57** | 0.28% (5) | 4698 MB (--0.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · INT8` | 1,760 | 0.0168 | 0.0581 | **0.92** | 1.76% (31) | 3329 MB (-28.6%) | 71.7% → 71.7% |
| `EXAONE-3.5-2.4B-Instruct · NF4+F4(DOWN,O)` | 1,760 | 0.0825 | 0.4164 | **4.16** | 5.06% (89) | 2653 MB (-43.1%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4` | 1,760 | 0.1023 | 0.5702 | **9.47** | 5.74% (101) | 2322 MB (-50.2%) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B-Instruct · KV_INT4` | 1,760 | 0.1202 | 0.6056 | **8.58** | 5.74% (101) | 4698 MB (--0.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | 1,760 | 0.2294 | 1.1240 | **13.89** | 7.56% (133) | 2243 MB (-51.9%) | - |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q8_0` | 1,760 | 0.0040 | 0.0044 | **0.66** | 0.74% (13) | 2986 MB (-41.9%) | 71.7% → 71.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q5_K_M` | 1,760 | 0.0279 | 0.0860 | **8.31** | 2.78% (49) | 2196 MB (-57.3%) | 71.7% → 68.3% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_EN` | 1,760 | 0.0491 | 0.2558 | **2.75** | 3.47% (61) | 1823 MB (-64.5%) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO` | 1,760 | 0.0559 | 0.2646 | **9.73** | 3.92% (69) | 1835 MB (-64.3%) | 71.7% → 66.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO_EN` | 1,760 | 0.0587 | 0.2924 | **9.22** | 4.43% (78) | 1836 MB (-64.3%) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | 1,760 | 0.0912 | 0.4167 | **16.12** | 4.09% (72) | 1835 MB (-64.3%) | 71.7% → 66.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | 1,760 | 0.1111 | 0.2889 | **16.12** | 4.43% (78) | 1970 MB (-61.7%) | 71.7% → 70.0% |
| `EXAONE-3.5-7.8B-Instruct · NF4` | 1,674 | 0.0702 | 0.3296 | **9.70** | 2.93% (49) | 7018 MB (-29.9%) | 70.0% → 68.3% |
| `Qwen2.5-3B-Instruct · KV_INT8` | 1,746 | 0.0277 | 0.0398 | **16.12** | 1.95% (34) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · INT8` | 1,746 | 0.1801 | 0.7917 | **16.12** | 6.36% (111) | 3566 MB (-40.5%) | 63.3% → 60.0% |
| `Qwen2.5-3B-Instruct · NF4+F4(MLP,ATTN)` | 1,746 | 0.3230 | 1.5229 | **15.96** | 10.25% (179) | 2660 MB (-55.6%) | - |
| `Qwen2.5-3B-Instruct · NF4+F4L4(ATTN)` | 1,746 | 0.3290 | 1.5805 | **15.62** | 10.65% (186) | 2328 MB (-61.1%) | - |
| `Qwen2.5-3B-Instruct · NF4` | 1,746 | 0.3559 | 1.7169 | **16.12** | 11.11% (194) | 2226 MB (-62.9%) | 63.3% → 66.7% |
| `Qwen2.5-3B-Instruct · NF4_KV_INT4` | 1,746 | 9.7299 | 16.1180 | **16.12** | 77.49% (1353) | 2131 MB (-64.4%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4` | 1,746 | 10.0005 | 16.1181 | **16.12** | 79.15% (1382) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct-GGUF · Q8_0` | 1,508 | 0.0369 | 0.0348 | **7.76** | 2.12% (32) | 3526 MB (-43.7%) | 65.0% → 61.7% |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | 1,508 | 0.1262 | 0.3582 | **16.12** | 4.38% (66) | 2494 MB (-60.2%) | 65.0% → 65.0% |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | 1,508 | 0.2257 | 0.9148 | **16.12** | 6.83% (103) | 2240 MB (-64.2%) | 65.0% → 63.3% |
| `Qwen2.5-7B-Instruct · INT8` | 1,225 | 0.0549 | 0.1239 | **16.12** | 3.51% (43) | 8918 MB (-8.6%) | 68.3% → 70.0% |
| `Qwen2.5-7B-Instruct · NF4` | 1,225 | 0.1686 | 0.5382 | **16.12** | 7.67% (94) | 5614 MB (-42.4%) | 68.3% → 70.0% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · KV_INT8` | `EXAONE-3.5-2.4B-Instruct · INT8` | `EXAONE-3.5-2.4B-Instruct · NF4+F4(DOWN,O)` | `EXAONE-3.5-2.4B-Instruct · NF4` | `EXAONE-3.5-2.4B-Instruct · KV_INT4` | `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | `EXAONE-3.5-2.4B-Instruct-GGUF · Q8_0` | `EXAONE-3.5-2.4B-Instruct-GGUF · Q5_K_M` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_EN` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO_EN` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `EXAONE-3.5-7.8B-Instruct · NF4` | `Qwen2.5-3B-Instruct · KV_INT8` | `Qwen2.5-3B-Instruct · INT8` | `Qwen2.5-3B-Instruct · NF4+F4(MLP,ATTN)` | `Qwen2.5-3B-Instruct · NF4+F4L4(ATTN)` | `Qwen2.5-3B-Instruct · NF4` | `Qwen2.5-3B-Instruct · NF4_KV_INT4` | `Qwen2.5-3B-Instruct · KV_INT4` | `Qwen2.5-3B-Instruct-GGUF · Q8_0` | `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `Qwen2.5-7B-Instruct · INT8` | `Qwen2.5-7B-Instruct · NF4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `refusal` | 0.0003 | 0.0049 | 0.4685 | 0.4395 | 0.1397 | 2.1119 | 0.0018 | 0.0113 | 0.0313 | 0.0169 | 0.0387 | 0.1976 | 0.0176 | 0.0001 | 0.0124 | 0.2374 | 0.7606 | 0.7482 | 0.8576 | 11.0260 | 11.6698 | 0.2923 | 0.2541 | 0.4540 | 0.3319 | 0.3099 |
| `grammar` | 0.0055 | 0.0371 | 0.1850 | 0.2229 | 0.2382 | 0.3793 | 0.0152 | 0.0417 | 0.0977 | 0.1320 | 0.1248 | 0.2050 | 0.1532 | 0.1234 | 0.0698 | 0.5123 | 0.5971 | 0.4947 | 0.5651 | 11.6072 | 11.4696 | 0.4215 | 0.4641 | 1.0023 | 0.0354 | 0.1620 |
| `arithmetic` | 0.0005 | 0.0172 | 0.0914 | 0.1550 | 0.2027 | 0.3734 | 0.0024 | 0.0336 | 0.0912 | 0.0975 | 0.0924 | 0.1502 | 0.3150 | 0.0274 | 0.0400 | 0.2310 | 0.2948 | 0.4329 | 0.4829 | 9.9300 | 10.1282 | 0.1102 | 0.1904 | 0.3480 | 0.0687 | 0.2732 |
| `long_ctx` | 0.0012 | 0.0174 | 0.0891 | 0.1088 | 0.2124 | 0.2638 | 0.0025 | 0.0241 | 0.0638 | 0.0541 | 0.0575 | 0.0881 | 0.0707 | 0.0853 | 0.0107 | 0.1872 | 0.3984 | 0.3324 | 0.3435 | 9.9608 | 10.0671 | 0.0180 | 0.0895 | 0.1746 | 0.0094 | 0.4217 |
| `citation` | 0.0008 | 0.0213 | 0.0926 | 0.1028 | 0.1482 | 0.3228 | 0.0037 | 0.0276 | 0.0350 | 0.0356 | 0.0382 | 0.0594 | 0.0320 | 0.0897 | 0.0189 | 0.1384 | 0.1798 | 0.1986 | 0.2915 | 9.7460 | 9.2111 | 0.0445 | 0.3995 | 0.2391 | 0.0671 | 0.1798 |
| `json` | 0.0001 | 0.0018 | 0.0056 | 0.0111 | 0.0148 | 0.0165 | 0.0001 | 0.0018 | 0.0058 | 0.0056 | 0.0114 | 0.0104 | 0.0017 | 0.0456 | 0.0056 | 0.0731 | 0.1429 | 0.1720 | 0.1855 | 8.6929 | 8.9133 | 0.0057 | 0.0458 | 0.0855 | 0.0091 | 0.0264 |

## Flip Taxonomy (4,706 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 2732 | 58.1% |
| `digit_shift` | 726 | 15.4% |
| `byte_fallback_garble` | 454 | 9.6% |
| `korean_particle` | 329 | 7.0% |
| `markdown_format` | 122 | 2.6% |
| `leading_whitespace` | 112 | 2.4% |
| `eos_stop` | 110 | 2.3% |
| `numeric_punctuation` | 100 | 2.1% |
| `section_symbol` | 21 | 0.4% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | `5` → `2` | `digit_shift` |
| `Qwen2.5-3B-Instruct · NF4` | `HC01` | `citation` | **16.12** | ` �` → ` 주` | `byte_fallback_garble` |
| `Qwen2.5-7B-Instruct · INT8` | `HA04` | `arithmetic` | **16.12** | `��` → `фе` | `byte_fallback_garble` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | `HA07` | `arithmetic` | **16.12** | ` 육` → ` ` | `lexical_other` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `HA04` | `arithmetic` | **16.12** | ` \$` → ` ` | `lexical_other` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `HA07` | `arithmetic` | **16.12** | ` 육` → ` ` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HG08` | `grammar` | **16.12** | `<byte:5140>` → ` 후` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HL03` | `long_ctx` | **16.12** | `<byte:16235>` → `,` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HG05` | `grammar` | **16.12** | `<byte:244>` → `��` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HG08` | `grammar` | **16.12** | `<byte:5140>` → ` 후` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HL03` | `long_ctx` | **16.12** | `<byte:16235>` → `,` | `lexical_other` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `HA02` | `arithmetic` | **16.12** | `0` → ` ` | `digit_shift` |
