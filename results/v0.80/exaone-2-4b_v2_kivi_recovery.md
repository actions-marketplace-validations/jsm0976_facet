# facet v0.80 60q v2 KIVI Recovery — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int4` | 0.1202 | — | 0.6056 | 8.58 | 5.74% (101) | — | 61.7% | 4698 MB | — |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int4_kivi_sink` | 0.0196 | -83.7% | 0.0695 | 1.64 | 1.88% (33) | -3.86 pp | 68.3% | 4698 MB | 0 MB |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+kv_int4` | 0.2294 | +90.8% | 1.1240 | 13.89 | 7.56% (133) | +1.82 pp | 65.0% | 2243 MB | -2455 MB |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+kv_int4_kivi_sink` | 0.1184 | -1.5% | 0.6254 | 10.48 | 5.97% (105) | +0.23 pp | 65.0% | 2243 MB | -2455 MB |
