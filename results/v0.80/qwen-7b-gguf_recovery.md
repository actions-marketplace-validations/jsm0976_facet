# facet v0.80 GGUF Recovery — Qwen/Qwen2.5-7B-Instruct-GGUF

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-7B-Instruct-GGUF` | `q8_0` | 0.1952 | — | 0.2420 | 16.12 | 4.33% (52) | — | 70.0% | 7537 MB | — |
| `Qwen2.5-7B-Instruct-GGUF` | `q4_k_m` | 0.2495 | +27.8% | 0.5019 | 16.12 | 6.91% (83) | +2.58 pp | 70.0% | 4668 MB | -2869 MB |
| `Qwen2.5-7B-Instruct-GGUF` | `iq4_xs` | 0.3238 | +65.9% | 0.7283 | 16.12 | 7.91% (95) | +3.58 pp | 70.0% | 4138 MB | -3399 MB |
