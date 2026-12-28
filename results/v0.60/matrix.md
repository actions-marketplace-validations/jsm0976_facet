# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q8_0` | 1,760 | 0.0040 | 0.0044 | **0.66** | 0.74% (13) | 2986 MB (-41.9%) | 71.7% → 71.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q5_K_M` | 1,760 | 0.0279 | 0.0860 | **8.31** | 2.78% (49) | 2196 MB (-57.3%) | 71.7% → 68.3% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_EN` | 1,760 | 0.0491 | 0.2558 | **2.75** | 3.47% (61) | 1823 MB (-64.5%) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO` | 1,760 | 0.0559 | 0.2646 | **9.73** | 3.92% (69) | 1835 MB (-64.3%) | 71.7% → 66.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO_EN` | 1,760 | 0.0587 | 0.2924 | **9.22** | 4.43% (78) | 1836 MB (-64.3%) | 71.7% → 70.0% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | 1,760 | 0.0912 | 0.4167 | **16.12** | 4.09% (72) | 1835 MB (-64.3%) | 71.7% → 66.7% |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | 1,760 | 0.1111 | 0.2889 | **16.12** | 4.43% (78) | 1970 MB (-61.7%) | 71.7% → 70.0% |
| `Qwen2.5-3B-Instruct-GGUF · Q8_0` | 1,508 | 0.0369 | 0.0348 | **7.76** | 2.12% (32) | 3526 MB (-43.7%) | 65.0% → 61.7% |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | 1,508 | 0.1262 | 0.3582 | **16.12** | 4.38% (66) | 2494 MB (-60.2%) | 65.0% → 65.0% |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | 1,508 | 0.2257 | 0.9148 | **16.12** | 6.83% (103) | 2240 MB (-64.2%) | 65.0% → 63.3% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct-GGUF · Q8_0` | `EXAONE-3.5-2.4B-Instruct-GGUF · Q5_K_M` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_EN` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_KO_EN` | `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `Qwen2.5-3B-Instruct-GGUF · Q8_0` | `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `grammar` | 0.0152 | 0.0417 | 0.0977 | 0.1320 | 0.1248 | 0.2050 | 0.1532 | 0.4215 | 0.4641 | 1.0023 |
| `refusal` | 0.0018 | 0.0113 | 0.0313 | 0.0169 | 0.0387 | 0.1976 | 0.0176 | 0.2923 | 0.2541 | 0.4540 |
| `citation` | 0.0037 | 0.0276 | 0.0350 | 0.0356 | 0.0382 | 0.0594 | 0.0320 | 0.0445 | 0.3995 | 0.2391 |
| `arithmetic` | 0.0024 | 0.0336 | 0.0912 | 0.0975 | 0.0924 | 0.1502 | 0.3150 | 0.1102 | 0.1904 | 0.3480 |
| `long_ctx` | 0.0025 | 0.0241 | 0.0638 | 0.0541 | 0.0575 | 0.0881 | 0.0707 | 0.0180 | 0.0895 | 0.1746 |
| `json` | 0.0001 | 0.0018 | 0.0058 | 0.0056 | 0.0114 | 0.0104 | 0.0017 | 0.0057 | 0.0458 | 0.0855 |

## Flip Taxonomy (621 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 397 | 63.9% |
| `markdown_format` | 55 | 8.9% |
| `korean_particle` | 53 | 8.5% |
| `leading_whitespace` | 53 | 8.5% |
| `digit_shift` | 41 | 6.6% |
| `byte_fallback_garble` | 12 | 1.9% |
| `numeric_punctuation` | 10 | 1.6% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `EXAONE-3.5-2.4B-Instruct-GGUF · IQ4_XS_NONE` | `HA07` | `arithmetic` | **16.12** | ` 육` → ` ` | `lexical_other` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `HA04` | `arithmetic` | **16.12** | ` \$` → ` ` | `lexical_other` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `HA07` | `arithmetic` | **16.12** | ` 육` → ` ` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HG08` | `grammar` | **16.12** | `<byte:5140>` → ` 후` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HL03` | `long_ctx` | **16.12** | `<byte:16235>` → `,` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HG05` | `grammar` | **16.12** | `<byte:244>` → `��` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HG08` | `grammar` | **16.12** | `<byte:5140>` → ` 후` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q5_K_M` | `HL03` | `long_ctx` | **16.12** | `<byte:16235>` → `,` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HG05` | `grammar` | **15.84** | `` → `
` | `leading_whitespace` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HA04` | `arithmetic` | **15.26** | `4` → `<byte:124194>` | `digit_shift` |
| `EXAONE-3.5-2.4B-Instruct-GGUF · Q4_K_M` | `HA02` | `arithmetic` | **14.94** | ` ` → ` \` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · Q4_K_M` | `HL08` | `long_ctx` | **14.66** | ` 다른` → `<byte:10764>` | `lexical_other` |
