# facet matrix — Cross-Model / Precision Comparison

## Summary

| Run | Tokens | Mean KL | p95 KL | Max KL | Top-1 Flip | VRAM | Free-Gen Acc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen3-1.7B · KV_INT4_KIVI_SINK` | 14,024 | 0.0232 | 0.0901 | **13.36** | 2.90% (407) | 4173 MB (-0.0%) | 63.3% → 55.0% |
| `Qwen3-1.7B · INT8` | 14,533 | 0.0382 | 0.1226 | **16.12** | 3.35% (487) | 2831 MB (-32.2%) | 60.0% → 53.3% |
| `Qwen3-1.7B · KV_INT4_KIVI_SINK` | 14,533 | 0.0415 | 0.1202 | **16.12** | 3.21% (466) | 4173 MB (-0.0%) | 60.0% → 55.0% |
| `Qwen3-1.7B · NF4` | 14,024 | 0.2422 | 1.2110 | **16.01** | 10.73% (1505) | 2179 MB (-47.8%) | 63.3% → 55.0% |
| `Qwen3-1.7B · NF4` | 14,533 | 0.2708 | 1.3090 | **16.12** | 10.39% (1510) | 2179 MB (-47.8%) | 60.0% → 58.3% |
| `Qwen3-1.7B · NF4` | 7,680 | 0.2837 | 1.5363 | **16.11** | 11.32% (869) | 2179 MB (-47.8%) | 56.7% → 60.0% |
| `Qwen3-1.7B · KV_INT4` | 14,533 | 12.6351 | 16.1181 | **16.12** | 92.58% (13454) | 4173 MB (-0.0%) | 60.0% → 0.0% |

## Axis Mean KL Heatmap (nats)

| Axis | `Qwen3-1.7B · KV_INT4_KIVI_SINK` | `Qwen3-1.7B · INT8` | `Qwen3-1.7B · KV_INT4_KIVI_SINK` | `Qwen3-1.7B · NF4` | `Qwen3-1.7B · NF4` | `Qwen3-1.7B · NF4` | `Qwen3-1.7B · KV_INT4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `long_ctx` | 0.0596 | 0.0556 | 0.0707 | 0.3847 | 0.2663 | 0.0000 | 13.9632 |
| `refusal` | 0.0234 | 0.0546 | 0.0546 | 0.2650 | 0.4203 | 0.0000 | 13.1027 |
| `json` | 0.0163 | 0.0203 | 0.0228 | 0.2287 | 0.2790 | 0.0000 | 12.8318 |
| `citation` | 0.0229 | 0.0426 | 0.0543 | 0.2596 | 0.2821 | 0.0000 | 12.7795 |
| `grammar` | 0.0205 | 0.0448 | 0.0403 | 0.2530 | 0.2782 | 0.0000 | 12.4593 |
| `arithmetic` | 0.0100 | 0.0138 | 0.0121 | 0.1201 | 0.1504 | 0.0000 | 10.8181 |
| `code` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.2837 | 0.0000 |

## Flip Taxonomy (18,698 total top-1 flips)

| Pattern | Count | Share |
| --- | ---: | ---: |
| `lexical_other` | 15064 | 80.6% |
| `digit_shift` | 2081 | 11.1% |
| `numeric_punctuation` | 627 | 3.4% |
| `byte_fallback_garble` | 368 | 2.0% |
| `leading_whitespace` | 269 | 1.4% |
| `korean_particle` | 145 | 0.8% |
| `section_symbol` | 105 | 0.6% |
| `markdown_format` | 23 | 0.1% |
| `eos_stop` | 16 | 0.1% |

## Top Worst Token Spikes

| Run | ID | Axis | KL | Flip (`Base → Q`) | Tag |
| --- | --- | --- | ---: | --- | --- |
| `Qwen3-1.7B · INT8` | `HC08` | `citation` | **16.12** | ` 교` → ` �` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HG04` | `grammar` | **16.12** | ` 가` → ` �` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HL03` | `long_ctx` | **16.12** | ` �` → `임` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HL03` | `long_ctx` | **16.12** | ` �` → ` ス` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HL06` | `long_ctx` | **16.12** | ` �` → `임` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HL09` | `long_ctx` | **16.12** | ` ス` → ` �` | `byte_fallback_garble` |
| `Qwen3-1.7B · INT8` | `HL10` | `long_ctx` | **16.12** | `임` → ` �` | `byte_fallback_garble` |
| `Qwen3-1.7B · KV_INT4` | `HA01` | `arithmetic` | **16.12** | `,` → `
` | `numeric_punctuation` |
| `Qwen3-1.7B · KV_INT4` | `HA01` | `arithmetic` | **16.12** | `4` → ` ` | `digit_shift` |
| `Qwen3-1.7B · KV_INT4` | `HA01` | `arithmetic` | **16.12** | ` items` → `,` | `lexical_other` |
| `Qwen3-1.7B · KV_INT4` | `HA01` | `arithmetic` | **16.12** | `1` → `
` | `digit_shift` |
| `Qwen3-1.7B · KV_INT4` | `HA01` | `arithmetic` | **16.12** | `2` → `
` | `digit_shift` |
