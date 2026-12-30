# facet Logit-Lens — Qwen/Qwen2.5-3B-Instruct (fp16+int4)

- **Model:** `Qwen/Qwen2.5-3B-Instruct` (`fp16` → `fp16+int4`) · **Layers:** `36` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `0.0` / `35` (`0.0%` depth)
- **Dominant Origin Band:** `early` → **Recommended `--keep-fp16`:** `first_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.015625`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HJ01` | `json` | 29 | `}` → `,` | 10.3099 | **L0** (0.0%) | L3 | +11.2014 | `early` |
| `HL01` | `long_ctx` | 47 | `0` → ` [` | 16.1180 | **L0** (0.0%) | L33 | +10.4799 | `early` |
| `HJ01` | `json` | 13 | `4` → `",` | 16.1180 | **L0** (0.0%) | L34 | +7.8409 | `early` |
| `HA02` | `arithmetic` | 4 | `0` → ` ` | 16.1180 | **L0** (0.0%) | L35 | +12.3906 | `early` |
| `HC01` | `citation` | 3 | `4` → ` ` | 16.1180 | **L0** (0.0%) | L32 | +13.2201 | `early` |
| `HJ02` | `json` | 18 | `}` → `"` | 4.5297 | **L0** (0.0%) | L0 | +12.6523 | `early` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L11 | 6 | 5.5801 |
| `middle` | L12–L23 | 0 | 4.8395 |
| `late` | L24–L35 | 0 | 8.8103 |
