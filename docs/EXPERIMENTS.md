# Desktop Experiment Protocol (`RTX 4070 SUPER 12GB`)

Target machine: **Ryzen 7 7800X3D · 64 GB RAM · RTX 4070 SUPER (12 GB VRAM)**

## 1. Environment Setup (Desktop)

```powershell
git clone https://github.com/jsm0976/facet.git
cd facet
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -e ".[gpu]"
```

Verify CUDA visibility before starting:

```powershell
python -c "import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

## 2. Two-Track Evaluation Design

Running only teacher-forced scoring hides greedy output compounding; running only free generation breaks 1:1 token alignment. `scripts/run_desktop_suite.ps1` separates both:

1. **Free generation (`_free.jsonl`)** — measures real task accuracy (`pass@1`) per Korean axis (`arithmetic`, `citation`, `grammar`, `json`, `refusal`, `long_ctx`), `TTFT`, `tok/s`, and peak `VRAM`.
2. **Teacher-forced aligned scoring (`_tf.jsonl`)** — evaluates quantized logits at exact baseline `FP16` `token_id` positions so `KL`, `JS`, entropy shift, and `Top-1 Flip Rate` never drift due to sequence divergence.

## 3. VRAM Budget & Experiment Matrix (`v0.2.0` → `v0.3.0`)

| Model | Params | `FP16` | `INT8` | `NF4` (4-bit) | Target Milestone |
| --- | ---: | ---: | ---: | ---: | --- |
| `LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct` | 2.4B | ~5.0 GB | ~2.7 GB | ~1.9 GB | `v0.2.0` (fits comfortably) |
| `Qwen/Qwen2.5-3B-Instruct` | 3.1B | ~6.4 GB | ~3.4 GB | ~2.3 GB | `v0.2.0` (fits comfortably) |
| `Qwen/Qwen2.5-7B-Instruct` | 7.6B | CPU offload* | ~8.2 GB | ~5.4 GB | `v0.3.0` (`INT8`/`NF4` vs `BF16` via offload or Colab) |
| `LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct` | 7.8B | CPU offload* | ~8.4 GB | ~5.6 GB | `v0.3.0` |

*\*64 GB system RAM allows slow `FP16` CPU-offload reference runs for 7B/8B when validating 4-bit drift.*

## 4. Run Order

```powershell
# Step 1: 12-prompt smoke test (~1 min)
.\scripts\run_desktop_suite.ps1 -Quick

# Step 2: Full 180-prompt Korean 6-axis suite (v0.2.0)
.\scripts\run_desktop_suite.ps1
```

Artifacts produced in `runs/`:
- `*_score.md` — accuracy per Korean axis (before vs. after quantization)
- `*_fp16_vs_*.md` — `Mean / p95 / Max KL`, `Top-1 Flip Rate`, `tok/s`, `VRAM`
- `*_fp16_vs_*.html` — standalone interactive X-ray viewer

## 5. Planned `v0.3.0` Ablation: Korean vs. English Calibration

Once `v0.2.0` baseline traces are committed:
- Compare `AWQ` / `GPTQ` calibrated on **English C4/Pile** vs **Korean legal/news/wiki** (`128` samples each).
- Measure whether Korean-calibrated 4-bit recovers `citation`, `grammar`, and `refusal` axes with lower KL spikes.
- Promote real `runs/*_fp16_vs_nf4.html` into `jsm0976.github.io/demos/facet-xray.html` and add `facet` to the main portfolio cards.
