# facet v0.50 Recovery — EXAONE-3.5-2.4B (Projection vs Block)

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EXAONE-3.5-2.4B-Instruct` | `nf4` | 0.1023 | — | 0.5702 | 9.47 | 5.74% (101) | — | 70.0% | 2322 MB | — |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+f4(down,o)` | 0.0825 | -19.4% | 0.4164 | 4.16 | 5.06% (89) | -0.68 pp | 66.7% | 2653 MB | +331 MB |
| `EXAONE-3.5-2.4B-Instruct` | `nf4+first_4` | 0.0776 | -24.2% | 0.4571 | 4.33 | 5.23% (92) | -0.51 pp | 66.7% | 3272 MB | +949 MB |
