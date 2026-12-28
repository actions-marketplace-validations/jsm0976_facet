# facet v0.80 Long-Context KIVI Recovery — Qwen/Qwen2.5-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4` | 15.8555 | — | 16.1181 | 16.12 | 100.00% (107) | — | 0.0% | 9094 MB | — |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_sink` | 16.1150 | +1.6% | 16.1181 | 16.12 | 100.00% (107) | +0.00 pp | 0.0% | 9089 MB | -5 MB |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_kivi` | 0.0019 | -100.0% | 0.0051 | 0.09 | 0.00% (0) | -100.00 pp | 100.0% | 9094 MB | -0 MB |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_kivi_sink` | 0.0020 | -100.0% | 0.0106 | 0.08 | 0.00% (0) | -100.00 pp | 100.0% | 9094 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `nf4+kv_int4_kivi_sink` | 0.0009 | -100.0% | 0.0056 | 0.04 | 0.00% (0) | -100.00 pp | 100.0% | 5174 MB | -3920 MB |
