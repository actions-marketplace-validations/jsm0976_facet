# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Llama-3.2-3B-Instruct · KV_INT4_KIVI_SINK` | 90 | 0.0116 | 0.0298 | **0.73** | 0.00% (0) | 10080 MB (--0.0%) | 100.0% → 100.0% |
| `Llama-3.2-3B-Instruct · KV_INT4_KIVI_SINK` | 1,440 | 0.0300 | 0.1333 | **8.97** | 2.22% (32) | 6298 MB (--0.8%) | 66.7% → 61.7% |
| `Llama-3.2-3B-Instruct · KV_INT4` | 90 | 0.0312 | 0.2182 | **0.94** | 2.22% (2) | 10081 MB (--0.0%) | 100.0% → 100.0% |
| `Llama-3.2-3B-Instruct · INT8` | 1,440 | 0.0479 | 0.1875 | **11.13** | 3.12% (45) | 3686 MB (-41.0%) | 66.7% → 65.0% |
| `Llama-3.2-3B-Instruct · KV_INT4` | 1,440 | 0.0980 | 0.4831 | **5.77** | 5.35% (77) | 6298 MB (--0.8%) | 66.7% → 63.3% |
| `Llama-3.2-3B-Instruct · NF4` | 1,440 | 0.1343 | 0.6583 | **9.94** | 6.25% (90) | 2383 MB (-61.9%) | 66.7% → 60.0% |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q8_0` | 107 | 0.0010 | 0.0011 | **0.06** | 1.87% (2) | 3567 MB (-3.1%) | - |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | 107 | 3.3519 | 16.1181 | **16.12** | 32.71% (35) | 3470 MB (-5.8%) | - |
| `Qwen2.5-7B-Instruct-GGUF · Q8_0` | 1,201 | 0.0271 | 0.0057 | **16.12** | 1.17% (14) | 7532 MB (-8.7%) | 71.7% → 71.7% |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | 1,201 | 0.1804 | 0.4134 | **16.12** | 5.00% (60) | 4615 MB (-44.0%) | 71.7% → 66.7% |

## Axis Mean KL Heatmap (nats)

| Axis | `Llama-3.2-3B-Instruct · KV_INT4_KIVI_SINK` | `Llama-3.2-3B-Instruct · KV_INT4_KIVI_SINK` | `Llama-3.2-3B-Instruct · KV_INT4` | `Llama-3.2-3B-Instruct · INT8` | `Llama-3.2-3B-Instruct · KV_INT4` | `Llama-3.2-3B-Instruct · NF4` | `Qwen2.5-3B-Instruct-GGUF · KV_Q8_0` | `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `Qwen2.5-7B-Instruct-GGUF · Q8_0` | `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `long_ctx` | 0.0054 | 0.0552 | 0.0187 | 0.0401 | 0.1886 | 0.1807 | 0.0010 | 3.3318 | 0.0027 | 0.2117 |
| `citation` | 0.0000 | 0.0206 | 0.0000 | 0.7483 | 0.1157 | 0.6975 | 0.0000 | 0.0000 | 0.0087 | 0.4566 |
| `grammar` | 0.0000 | 0.0349 | 0.0000 | 0.0690 | 0.1523 | 0.4012 | 0.0000 | 0.0000 | 0.0071 | 0.1135 |
| `arithmetic` | 0.0000 | 0.0808 | 0.0000 | 0.1560 | 0.1472 | 0.2034 | 0.0000 | 0.0000 | 0.0450 | 0.2639 |
| `refusal` | 0.0000 | 0.0081 | 0.0000 | 0.1004 | 0.1107 | 0.1058 | 0.0000 | 0.0000 | 0.0004 | 0.0035 |
| `json` | 0.0000 | 0.0095 | 0.0000 | 0.0154 | 0.0447 | 0.0572 | 0.0000 | 0.0000 | 0.0011 | 0.0165 |

## Flip Taxonomy (357 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 182 | 51.0% |
| `digit_shift` | 65 | 18.2% |
| `byte_fallback_garble` | 35 | 9.8% |
| `korean_particle` | 33 | 9.2% |
| `leading_whitespace` | 15 | 4.2% |
| `eos_stop` | 12 | 3.4% |
| `numeric_punctuation` | 7 | 2.0% |
| `markdown_format` | 6 | 1.7% |
| `section_symbol` | 2 | 0.6% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC01` | `long_ctx` | **16.12** | `-` → `7` | `digit_shift` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC07` | `long_ctx` | **16.12** | `8` → `-` | `digit_shift` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC10` | `long_ctx` | **16.12** | `-` → `user` | `markdown_format` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC10` | `long_ctx` | **16.12** | `7` → `ск` | `digit_shift` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC13` | `long_ctx` | **16.12** | `-` → `wen` | `markdown_format` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC14` | `long_ctx` | **16.12** | `2` → `8` | `digit_shift` |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | `HA03` | `arithmetic` | **16.12** | ` ` → `1` | `digit_shift` |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | `HA07` | `arithmetic` | **16.12** | ` **` → ` ` | `lexical_other` |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | `HA10` | `arithmetic` | **16.12** | ` ` → ` \(` | `lexical_other` |
| `Qwen2.5-7B-Instruct-GGUF · Q4_K_M` | `HL01` | `long_ctx` | **16.12** | `age` → `�` | `byte_fallback_garble` |
| `Qwen2.5-7B-Instruct-GGUF · Q8_0` | `HA01` | `arithmetic` | **16.12** | `<byte:40771>` → ` 가` | `lexical_other` |
| `Qwen2.5-3B-Instruct-GGUF · KV_Q4_0` | `LC04` | `long_ctx` | **16.12** | `V` → `<byte:168>` | `lexical_other` |
