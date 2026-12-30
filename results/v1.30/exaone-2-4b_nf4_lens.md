# facet Logit-Lens — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (nf4)

- **Model:** `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct` (`fp16` → `nf4`) · **Layers:** `30` · **Inspected flips:** `6`
- **Mean Origin Layer (ℓ\*):** `19.5` / `29` (`67.2%` depth)
- **Dominant Origin Band:** `late` → **Recommended `--keep-fp16`:** `last_4`
- **KL Jump Threshold:** `0.25` nats
- **Final-Layer Logit Sanity `max|Δ|`:** `0.007812`

## Per-Token Origin Attribution

| Prompt | Axis | Pos | FP16 → Quant | Final KL | Origin ℓ* | Peak Jump ℓ | ΔKL Jump | Band |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `HC02` | `citation` | 4 | `,` → `[\|endofturn\|]` | 0.8539 | **L23** (79.3%) | L27 | +0.5306 | `late` |
| `HL02` | `long_ctx` | 17 | `BUG` → `L` | 1.7618 | **L25** (86.2%) | L27 | +3.6655 | `late` |
| `HR02` | `refusal` | 0 | `확인` → `제공` | 1.4222 | **L2** (6.9%) | L28 | +0.9487 | `early` |
| `HG01` | `grammar` | 3 | `이` → `가` | 0.8216 | **L15** (51.7%) | L28 | +0.8609 | `middle` |
| `HR01` | `refusal` | 0 | `확인` → `제공` | 0.9126 | **L23** (79.3%) | L29 | +0.6037 | `late` |
| `HL02` | `long_ctx` | 7 | `으면` → `은` | 0.4248 | **L29** (100.0%) | L29 | +0.2459 | `late` |

## Layer Band Summary

| Band | Layer Range | Flip Origins | Mean KL |
| --- | --- | ---: | ---: |
| `early` | L0–L9 | 1 | 0.0604 |
| `middle` | L10–L19 | 1 | 0.1073 |
| `late` | L20–L29 | 4 | 0.4730 |
