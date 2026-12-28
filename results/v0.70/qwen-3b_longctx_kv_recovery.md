# facet v0.70 Long-Context KV-Cache — Qwen/Qwen2.5-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int8` | 0.0001 | — | 0.0001 | 0.00 | 0.00% (0) | — | 100.0% | 9094 MB | — |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4` | 15.8555 | +31710922.0% | 16.1181 | 16.12 | 100.00% (107) | +100.00 pp | 0.0% | 9094 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `nf4+kv_int4` | 16.1150 | +32229864.0% | 16.1181 | 16.12 | 100.00% (107) | +100.00 pp | 0.0% | 5174 MB | -3920 MB |
