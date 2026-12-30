# facet Logit-Lens — Qwen/Qwen2.5-3B-Instruct (nf4)

- **Model:** `Qwen/Qwen2.5-3B-Instruct` (`fp16` → `nf4`) · **Layers:** `36` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `2.67` / `35` (`7.6%` depth)
- **Dominant Origin Band:** `early` → **Recommended `--keep-fp16`:** `first_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.125`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HC01` | `citation` | 22 | `5` → `2` | 6.0137 | **L0** (0.0%) | L33 | +14.8652 | `early` |
| `HG01` | `grammar` | 16 | ` 접` → `태` | 2.3430 | **L3** (8.6%) | L11 | +1.8346 | `early` |
| `HG01` | `grammar` | 12 | `(` → `는` | 2.8084 | **L0** (0.0%) | L30 | +0.9954 | `early` |
| `HA02` | `arithmetic` | 1 | `5` → `4` | 5.3589 | **L4** (11.4%) | L35 | +4.0842 | `early` |
| `HJ01` | `json` | 2 | `":` → `":"` | 1.7541 | **L6** (17.1%) | L34 | +1.6091 | `early` |
| `HJ01` | `json` | 0 | `{"` → `{\n` | 1.4173 | **L3** (8.6%) | L28 | +0.8616 | `early` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L11 | 6 | 0.4938 |
| `middle` | L12–L23 | 0 | 0.7179 |
| `late` | L24–L35 | 0 | 1.6428 |
