# facet v0.95 60q v2 Recovery — unsloth/Llama-3.2-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Llama-3.2-3B-Instruct` | `int8` | 0.0479 | — | 0.1875 | 11.13 | 3.12% (45) | — | 65.0% | 3686 MB | — |
| `Llama-3.2-3B-Instruct` | `nf4` | 0.1343 | +180.6% | 0.6583 | 9.94 | 6.25% (90) | +3.12 pp | 60.0% | 2383 MB | -1303 MB |
| `Llama-3.2-3B-Instruct` | `fp16+kv_int4` | 0.0980 | +104.8% | 0.4831 | 5.77 | 5.35% (77) | +2.22 pp | 63.3% | 6298 MB | +2612 MB |
| `Llama-3.2-3B-Instruct` | `fp16+kv_int4_kivi_sink` | 0.0300 | -37.4% | 0.1333 | 8.97 | 2.22% (32) | -0.90 pp | 61.7% | 6298 MB | +2612 MB |
