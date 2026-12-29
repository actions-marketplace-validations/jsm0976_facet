# facet v0.95 Native llama.cpp KV-Cache — Qwen/Qwen2.5-3B-Instruct-GGUF (-c 8192)

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct-GGUF` | `kv_f16` | 0.0000 | — | 0.0000 | 0.00 | 0.00% (0) | — | 100.0% | 3682 MB | — |
| `Qwen2.5-3B-Instruct-GGUF` | `kv_q8_0` | 0.0010 | +0.0% | 0.0011 | 0.06 | 1.87% (2) | +1.87 pp | 100.0% | 3567 MB | -115 MB |
| `Qwen2.5-3B-Instruct-GGUF` | `kv_q4_0` | 3.3519 | +0.0% | 16.1181 | 16.12 | 32.71% (35) | +32.71 pp | 38.9% | 3470 MB | -212 MB |
