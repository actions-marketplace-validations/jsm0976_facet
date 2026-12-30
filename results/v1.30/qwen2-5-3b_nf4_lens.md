# facet Logit-Lens — Qwen/Qwen2.5-3B-Instruct (nf4)

- **Model:** `Qwen/Qwen2.5-3B-Instruct` (`fp16` → `nf4`) · **Layers:** `36` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `0.83` / `35` (`2.4%` depth)
- **Dominant Origin Band:** `early` → **Recommended `--keep-fp16`:** `first_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.0625`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HC01` | `citation` | 26 | ` �` → ` 주` | 0.0000 | **L0** (0.0%) | L33 | +8.7426 | `early` |
| `HC01` | `citation` | 22 | `5` → `2` | 6.0137 | **L0** (0.0%) | L33 | +14.8652 | `early` |
| `HL01` | `long_ctx` | 38 | `롤` → ` �` | 0.0000 | **L0** (0.0%) | L31 | +0.7806 | `early` |
| `HL01` | `long_ctx` | 8 | ` �` → ` rollback` | 0.0000 | **L0** (0.0%) | L33 | +8.1167 | `early` |
| `HR02` | `refusal` | 0 | `�` → `문` | 6.7699 | **L2** (5.7%) | L33 | +8.8761 | `early` |
| `HG01` | `grammar` | 16 | ` 접` → `태` | 2.3430 | **L3** (8.6%) | L11 | +1.8346 | `early` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L11 | 6 | 0.5032 |
| `middle` | L12–L23 | 0 | 0.7054 |
| `late` | L24–L35 | 0 | 1.8751 |
