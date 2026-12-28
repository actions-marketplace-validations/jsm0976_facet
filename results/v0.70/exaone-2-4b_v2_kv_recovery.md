# facet v0.70 60q v2 KV-Cache — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int8` | 0.0015 | — | 0.0015 | 0.57 | 0.28% (5) | — | 71.7% | 4698 MB | — |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int4` | 0.1202 | +7814.3% | 0.6056 | 8.58 | 5.74% (101) | +5.45 pp | 61.7% | 4698 MB | 0 MB |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+kv_int4` | 0.2294 | +15003.4% | 1.1240 | 13.89 | 7.56% (133) | +7.27 pp | 65.0% | 2243 MB | -2455 MB |
