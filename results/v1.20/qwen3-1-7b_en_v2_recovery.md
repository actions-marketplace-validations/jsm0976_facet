# facet v1.2.0 Qwen3-1.7B — en_v2 Recovery

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen3-1.7B` | `nf4` | 0.2422 | — | 1.2110 | 16.01 | 10.73% (1505) | — | 55.0% | 2179 MB | — |
| `Qwen3-1.7B` | `fp16+kv_int4_kivi_sink` | 0.0232 | -90.4% | 0.0901 | 13.36 | 2.90% (407) | -7.83 pp | 55.0% | 4173 MB | +1994 MB |
