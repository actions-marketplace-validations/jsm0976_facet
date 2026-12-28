# facet v0.80 60q v2 KIVI Recovery — Qwen/Qwen2.5-3B-Instruct

| Model | Config | Mean KL | Δ KL vs Uniform | p95 KL | Max KL | Top-1 Flip | Δ Flip | Free-Gen Acc | Peak VRAM | Δ VRAM |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4` | 10.0005 | — | 16.1181 | 16.12 | 79.15% (1382) | — | 3.3% | 6048 MB | — |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_sink` | 9.5547 | -4.5% | 16.1180 | 16.12 | 77.78% (1358) | -1.37 pp | 0.0% | 6048 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_kivi` | 0.1296 | -98.7% | 0.5224 | 15.19 | 5.50% (96) | -73.65 pp | 70.0% | 6048 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `fp16+kv_int4_kivi_sink` | 0.1023 | -99.0% | 0.4413 | 14.87 | 4.70% (82) | -74.46 pp | 66.7% | 6048 MB | 0 MB |
| `Qwen2.5-3B-Instruct` | `nf4+kv_int4_kivi_sink` | 0.3687 | -96.3% | 1.6919 | 16.03 | 12.08% (211) | -67.07 pp | 65.0% | 2132 MB | -3916 MB |
