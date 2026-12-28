# facet v0.70 60q v2 KV-Cache — Qwen/Qwen2.5-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int8` | 0.0277 | — | 0.0398 | 16.12 | 1.95% (34) | — | 68.3% | 6048 MB | — |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4` | 10.0005 | +36039.3% | 16.1181 | 16.12 | 79.15% (1382) | +77.20 pp | 3.3% | 6048 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `nf4+kv_int4` | 9.7299 | +35061.6% | 16.1180 | 16.12 | 77.49% (1353) | +75.54 pp | 3.3% | 2131 MB | -3917 MB |
