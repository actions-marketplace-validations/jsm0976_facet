# facet v0.80 GGUF Recovery — LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-7.8B-Instruct-GGUF` | `q8_0` | 0.0136 | — | 0.0023 | 14.30 | 0.48% (8) | — | 70.0% | 8021 MB | — |
| `EXAONE-3.5-7.8B-Instruct-GGUF` | `q4_k_m` | 0.0917 | +575.8% | 0.2037 | 16.12 | 3.45% (58) | +2.97 pp | 73.3% | 4817 MB | -3204 MB |
| `EXAONE-3.5-7.8B-Instruct-GGUF` | `iq4_xs` | 0.0986 | +626.4% | 0.2167 | 16.12 | 4.04% (68) | +3.57 pp | 70.0% | 4441 MB | -3580 MB |
