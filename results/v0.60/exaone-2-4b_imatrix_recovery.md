# facet v0.60 imatrix Recovery — EXAONE-2.4B (IQ4_XS)

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct-GGUF` | `iq4_xs_none` | 0.0912 | — | 0.4167 | 16.12 | 4.09% (72) | — | 66.7% | 1835 MB | — |
| `EXAONE-3.5-2.4B-Instruct-GGUF` | `iq4_xs_en` | 0.0491 | -46.2% | 0.2558 | 2.75 | 3.47% (61) | -0.62 pp | 70.0% | 1823 MB | -12 MB |
| `EXAONE-3.5-2.4B-Instruct-GGUF` | `iq4_xs_ko` | 0.0559 | -38.7% | 0.2646 | 9.73 | 3.92% (69) | -0.17 pp | 66.7% | 1835 MB | 0 MB |
| `EXAONE-3.5-2.4B-Instruct-GGUF` | `iq4_xs_ko_en` | 0.0587 | -35.6% | 0.2924 | 9.22 | 4.43% (78) | +0.34 pp | 70.0% | 1836 MB | +1 MB |
