# facet v0.70 Long-Context KV-Cache — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int8` | 0.0000 | — | 0.0002 | 0.00 | 0.00% (0) | — | 100.0% | 7757 MB | — |
| `EXAONE-3.5-2.4B-Instruct` | `fp16+kv_int4` | 0.0031 | +9703.1% | 0.0237 | 0.05 | 0.00% (0) | +0.00 pp | 100.0% | 7757 MB | 0 MB |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+kv_int4` | 0.0095 | +29506.2% | 0.0500 | 0.22 | 0.00% (0) | +0.00 pp | 100.0% | 5688 MB | -2069 MB |
