# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct · KV_INT8` | 107 | 0.0000 | 0.0002 | **0.00** | 0.00% (0) | 7757 MB (--0.1%) | 100.0% → 100.0% |
| `EXAONE-3.5-2.4B-Instruct · KV_INT8` | 1,760 | 0.0015 | 0.0015 | **0.57** | 0.28% (5) | 4698 MB (--0.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · KV_INT4` | 107 | 0.0031 | 0.0237 | **0.05** | 0.00% (0) | 7757 MB (--0.1%) | 100.0% → 100.0% |
| `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | 107 | 0.0095 | 0.0500 | **0.22** | 0.00% (0) | 5688 MB (-26.6%) | 100.0% → 100.0% |
| `EXAONE-3.5-2.4B-Instruct · KV_INT4` | 1,760 | 0.1202 | 0.6056 | **8.58** | 5.74% (101) | 4698 MB (--0.8%) | - |
| `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | 1,760 | 0.2294 | 1.1240 | **13.89** | 7.56% (133) | 2243 MB (-51.9%) | - |
| `Qwen2.5-3B-Instruct · KV_INT8` | 107 | 0.0001 | 0.0001 | **0.00** | 0.00% (0) | 9094 MB (--0.1%) | 100.0% → 100.0% |
| `Qwen2.5-3B-Instruct · KV_INT8` | 1,746 | 0.0277 | 0.0398 | **16.12** | 1.95% (34) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · NF4_KV_INT4` | 1,746 | 9.7299 | 16.1180 | **16.12** | 77.49% (1353) | 2131 MB (-64.4%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4` | 1,746 | 10.0005 | 16.1181 | **16.12** | 79.15% (1382) | 6048 MB (--0.9%) | - |
| `Qwen2.5-3B-Instruct · KV_INT4` | 107 | 15.8555 | 16.1181 | **16.12** | 100.00% (107) | 9094 MB (--0.1%) | 100.0% → 0.0% |
| `Qwen2.5-3B-Instruct · NF4_KV_INT4` | 107 | 16.1150 | 16.1181 | **16.12** | 100.00% (107) | 5174 MB (-43.0%) | 100.0% → 0.0% |

## Axis Mean KL Heatmap (nats)

| Axis | `EXAONE-3.5-2.4B-Instruct · KV_INT8` | `EXAONE-3.5-2.4B-Instruct · KV_INT8` | `EXAONE-3.5-2.4B-Instruct · KV_INT4` | `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | `EXAONE-3.5-2.4B-Instruct · KV_INT4` | `EXAONE-3.5-2.4B-Instruct · NF4_KV_INT4` | `Qwen2.5-3B-Instruct · KV_INT8` | `Qwen2.5-3B-Instruct · KV_INT8` | `Qwen2.5-3B-Instruct · NF4_KV_INT4` | `Qwen2.5-3B-Instruct · KV_INT4` | `Qwen2.5-3B-Instruct · KV_INT4` | `Qwen2.5-3B-Instruct · NF4_KV_INT4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `long_ctx` | 0.0000 | 0.0012 | 0.0031 | 0.0098 | 0.2124 | 0.2638 | 0.0001 | 0.0107 | 9.9608 | 10.0671 | 15.8333 | 16.1150 |
| `refusal` | 0.0000 | 0.0003 | 0.0000 | 0.0000 | 0.1397 | 2.1119 | 0.0000 | 0.0124 | 11.0260 | 11.6698 | 0.0000 | 0.0000 |
| `grammar` | 0.0000 | 0.0055 | 0.0000 | 0.0000 | 0.2382 | 0.3793 | 0.0000 | 0.0698 | 11.6072 | 11.4696 | 0.0000 | 0.0000 |
| `arithmetic` | 0.0000 | 0.0005 | 0.0000 | 0.0000 | 0.2027 | 0.3734 | 0.0000 | 0.0400 | 9.9300 | 10.1282 | 0.0000 | 0.0000 |
| `citation` | 0.0000 | 0.0008 | 0.0000 | 0.0000 | 0.1482 | 0.3228 | 0.0000 | 0.0189 | 9.7460 | 9.2111 | 0.0000 | 0.0000 |
| `json` | 0.0000 | 0.0001 | 0.0000 | 0.0000 | 0.0148 | 0.0165 | 0.0000 | 0.0056 | 8.6929 | 8.9133 | 0.0000 | 0.0000 |

## Flip Taxonomy (3,222 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 1726 | 53.6% |
| `digit_shift` | 705 | 21.9% |
| `byte_fallback_garble` | 277 | 8.6% |
| `korean_particle` | 182 | 5.6% |
| `eos_stop` | 126 | 3.9% |
| `numeric_punctuation` | 83 | 2.6% |
| `markdown_format` | 70 | 2.2% |
| `leading_whitespace` | 35 | 1.1% |
| `section_symbol` | 18 | 0.6% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC01` | `long_ctx` | **16.12** | `-` → `
` | `markdown_format` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC01` | `long_ctx` | **16.12** | `7` → `
` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC01` | `long_ctx` | **16.12** | `4` → ` 도` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC01` | `long_ctx` | **16.12** | `2` → `보` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC02` | `long_ctx` | **16.12** | `-` → `
` | `markdown_format` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC02` | `long_ctx` | **16.12** | `3` → `
` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC02` | `long_ctx` | **16.12** | `1` → `도` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC03` | `long_ctx` | **16.12** | `8` → `제` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC03` | `long_ctx` | **16.12** | `2` → ` 도` | `digit_shift` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC04` | `long_ctx` | **16.12** | `-` → ` [` | `markdown_format` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC04` | `long_ctx` | **16.12** | `9` → ` �` | `byte_fallback_garble` |
| `Qwen2.5-3B-Instruct · KV_INT4` | `LC04` | `long_ctx` | **16.12** | `0` → ` 도` | `digit_shift` |
