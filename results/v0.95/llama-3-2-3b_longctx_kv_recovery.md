# facet v0.95 Long-Context KV-Cache — unsloth/Llama-3.2-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Llama-3.2-3B-Instruct` | `fp16+kv_int4` | 0.0312 | — | 0.2182 | 0.94 | 2.22% (2) | — | 100.0% | 10081 MB | — |
| `Llama-3.2-3B-Instruct` | `fp16+kv_int4_kivi_sink` | 0.0116 | -62.8% | 0.0298 | 0.73 | 0.00% (0) | -2.22 pp | 100.0% | 10080 MB | -1 MB |
