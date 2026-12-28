# facet v0.50 Recovery — Qwen2.5-3B (Projection vs Block)

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct` | `nf4` | 0.3559 | — | 1.7169 | 16.12 | 11.11% (194) | — | 66.7% | 2226 MB | — |
| `Qwen2.5-3B-Instruct` | `nf4+f4l4(attn)` | 0.3290 | -7.6% | 1.5805 | 15.62 | 10.65% (186) | -0.46 pp | 66.7% | 2328 MB | +103 MB |
| `Qwen2.5-3B-Instruct` | `nf4+f4(mlp,attn)` | 0.3230 | -9.3% | 1.5229 | 15.96 | 10.25% (179) | -0.86 pp | 63.3% | 2660 MB | +434 MB |
| `Qwen2.5-3B-Instruct` | `nf4+first_4` | 0.3230 | -9.3% | 1.5229 | 15.96 | 10.25% (179) | -0.86 pp | 63.3% | 2660 MB | +434 MB |
