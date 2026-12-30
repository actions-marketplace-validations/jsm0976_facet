# facet Logit-Lens — Qwen/Qwen3-1.7B (nf4)

- **Model:** `Qwen/Qwen3-1.7B` (`fp16` → `nf4`) · **Layers:** `28` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `1.33` / `27` (`4.9%` depth)
- **Dominant Origin Band:** `early` → **Recommended `--keep-fp16`:** `first_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.125`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HR01` | `refusal` | 39 | ` free` → ` the` | 15.0434 | **L0** (0.0%) | L27 | +7.7796 | `early` |
| `HR01` | `refusal` | 37 | ` which` → ` but` | 10.8229 | **L0** (0.0%) | L20 | +13.4814 | `early` |
| `HC01` | `citation` | 22 | ` symbols` → ` specific` | 2.8883 | **L3** (11.1%) | L23 | +2.5996 | `early` |
| `HJ01` | `json` | 136 | ` synthetic` → ` precision` | 5.4441 | **L2** (7.4%) | L27 | +2.2833 | `early` |
| `HJ01` | `json` | 110 | ` string` → ` value` | 4.7978 | **L1** (3.7%) | L22 | +6.4382 | `early` |
| `HC01` | `citation` | 76 | ` that` → `.` | 1.0341 | **L2** (7.4%) | L18 | +4.7472 | `early` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L8 | 6 | 0.2656 |
| `middle` | L9–L18 | 0 | 0.7689 |
| `late` | L19–L27 | 0 | 4.1553 |
