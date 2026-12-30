# facet Logit-Lens — Qwen/Qwen3-1.7B (nf4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`) · **Layers:** `28` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `1.5` / `27` (`5.6%` depth)
- **Dominant Origin Band:** `early` → **Recommended `--keep-fp16`:** `first_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.125`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HL01` | `long_ctx` | 112 | ` 인` → ` �` | 0.0000 | **L0** (0.0%) | L21 | +0.6693 | `early` |
| `HL03` | `long_ctx` | 123 | ` �` → `임` | 0.0000 | **L1** (3.7%) | L17 | +0.7979 | `early` |
| `HL04` | `long_ctx` | 196 | ` �` → `업` | 0.0000 | **L3** (11.1%) | L25 | +15.6144 | `early` |
| `HL06` | `long_ctx` | 110 | ` �` → `임` | 0.0000 | **L1** (3.7%) | L13 | +0.6872 | `early` |
| `HL07` | `long_ctx` | 221 | ` �` → `업` | 0.0000 | **L3** (11.1%) | L23 | +11.6068 | `early` |
| `HL07` | `long_ctx` | 94 | `용` → ` �` | 0.0000 | **L1** (3.7%) | L21 | +0.7920 | `early` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L8 | 6 | 0.4860 |
| `middle` | L9–L18 | 0 | 0.8259 |
| `late` | L19–L27 | 0 | 0.8900 |
