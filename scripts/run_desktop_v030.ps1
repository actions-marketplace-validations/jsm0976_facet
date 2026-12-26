<#
.SYNOPSIS
  facet v0.3.0 desktop runner (RTX 4070 SUPER 12GB + 64GB RAM).
  Runs hard stress suite v2, optional 7B/8B scale sweep, layer sensitivity scan,
  and KO vs EN calibration ablation, then compiles a unified matrix dashboard.

.EXAMPLES
  # Hard 60-prompt v2 stress suite on existing 2.4B/3B models (~5 min)
  .\scripts\run_desktop_v030.ps1

  # Include 7B/8B models (uses 64GB system RAM offload for BF16 reference)
  .\scripts\run_desktop_v030.ps1 -Include7B

  # Run KO vs EN AWQ/GPTQ calibration ablation (requires autoawq or gptqmodel)
  .\scripts\run_desktop_v030.ps1 -RunCalib -CalibMethod awq
#>

param(
    [switch]$Include7B,
    [switch]$RunCalib,
    [switch]$RunLayerScan,
    [ValidateSet("awq", "gptq")][string]$CalibMethod = "awq",
    [string]$OutDir = "runs/v0.30"
)

$ErrorActionPreference = "Stop"
if (-not $env:USE_HUB_KERNELS) { $env:USE_HUB_KERNELS = "NO" }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

# 1. Hard 60q stress suite v2 on 2.4B & 3B
Write-Host "==> Running ko_diagnostic_v2.jsonl (60 hard stress prompts)" -ForegroundColor Cyan
$PromptsV2 = "examples/ko_diagnostic_v2.jsonl"
facet validate $PromptsV2

foreach ($Model in @("LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct", "Qwen/Qwen2.5-3B-Instruct")) {
    $Slug = ($Model.Split("/")[-1]).ToLower() -replace "[^a-z0-9]+", "-"
    $Base = Join-Path $OutDir "${Slug}_v2_fp16.jsonl"
    facet run-hf --model $Model --prompts $PromptsV2 --precision fp16 --max-new-tokens 64 --out $Base
    facet score $Base --prompts $PromptsV2 --out (Join-Path $OutDir "${Slug}_v2_fp16_score.md")

    foreach ($Mode in @("int8", "nf4")) {
        $Free = Join-Path $OutDir "${Slug}_v2_${Mode}_free.jsonl"
        $Tf = Join-Path $OutDir "${Slug}_v2_${Mode}_tf.jsonl"
        facet run-hf --model $Model --prompts $PromptsV2 --precision $Mode --max-new-tokens 64 --out $Free
        facet score $Free --prompts $PromptsV2 --out (Join-Path $OutDir "${Slug}_v2_${Mode}_score.md")
        facet run-hf --model $Model --prompts $PromptsV2 --precision $Mode --teacher-forcing-from $Base --out $Tf
        facet compare $Base $Tf --label-a fp16 --label-b $Mode --out (Join-Path $OutDir "${Slug}_v2_fp16_vs_${Mode}.md")
        facet xray $Base $Tf --label-a fp16 --label-b $Mode --title "facet X-ray v2 — $Model (FP16 vs $Mode)" --out (Join-Path $OutDir "${Slug}_v2_fp16_vs_${Mode}.html")
    }

    if ($RunLayerScan) {
        Write-Host "==> Layer sensitivity scan for $Model" -ForegroundColor Yellow
        facet layer-scan --model $Model --baseline $Base --precision nf4 --out (Join-Path $OutDir "${Slug}_layer_scan.md")
    }
}

# 2. Optional 7B/8B scale sweep
if ($Include7B) {
    Write-Host "`n==> 7B/8B scale sweep (uses 64GB RAM CPU offload for BF16 reference)" -ForegroundColor Green
    foreach ($Model7B in @("Qwen/Qwen2.5-7B-Instruct", "LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct")) {
        $Slug = ($Model7B.Split("/")[-1]).ToLower() -replace "[^a-z0-9]+", "-"
        $Base = Join-Path $OutDir "${Slug}_v2_bf16.jsonl"
        facet run-hf --model $Model7B --prompts $PromptsV2 --precision bf16 --max-new-tokens 64 --out $Base
        facet score $Base --prompts $PromptsV2 --out (Join-Path $OutDir "${Slug}_v2_fp16_score.md")
        foreach ($Mode in @("int8", "nf4")) {
            $Tf = Join-Path $OutDir "${Slug}_v2_${Mode}_tf.jsonl"
            $Free = Join-Path $OutDir "${Slug}_v2_${Mode}_free.jsonl"
            facet run-hf --model $Model7B --prompts $PromptsV2 --precision $Mode --max-new-tokens 64 --out $Free
            facet score $Free --prompts $PromptsV2 --out (Join-Path $OutDir "${Slug}_v2_${Mode}_score.md")
            facet run-hf --model $Model7B --prompts $PromptsV2 --precision $Mode --teacher-forcing-from $Base --out $Tf
            facet xray $Base $Tf --label-a bf16 --label-b $Mode --title "facet X-ray 7B — $Model7B (BF16 vs $Mode)" --out (Join-Path $OutDir "${Slug}_v2_fp16_vs_${Mode}.html")
        }
    }
}

# 3. Optional KO vs EN calibration ablation
if ($RunCalib) {
    Write-Host "`n==> KO vs EN $CalibMethod calibration ablation (Qwen2.5-3B)" -ForegroundColor Magenta
    $BaseQ = Join-Path $OutDir "qwen2-5-3b-instruct_v2_fp16.jsonl"
    foreach ($Lang in @("ko", "en")) {
        $CalibFile = "examples/calib_${Lang}_128.jsonl"
        $QDir = Join-Path $OutDir "qwen3b_${CalibMethod}_${Lang}"
        python scripts/run_calib_ablation.py --model Qwen/Qwen2.5-3B-Instruct --calib $CalibFile --method $CalibMethod --out-dir $QDir
        facet run-hf --model $QDir --prompts $PromptsV2 --precision fp16 --teacher-forcing-from $BaseQ --out (Join-Path $OutDir "qwen3b_${CalibMethod}_${Lang}_tf.jsonl")
        facet xray $BaseQ (Join-Path $OutDir "qwen3b_${CalibMethod}_${Lang}_tf.jsonl") --label-a fp16 --label-b "${CalibMethod}-${Lang}" --title "Calibration Ablation — Qwen2.5-3B ($CalibMethod $Lang)" --out (Join-Path $OutDir "qwen3b_v2_fp16_vs_${CalibMethod}_${Lang}.html")
    }
}

# 4. Build unified matrix dashboard
Write-Host "`n==> Building unified matrix dashboard..." -ForegroundColor Cyan
facet matrix $OutDir --pattern "*_v2_fp16_vs_*.html" --format md --out (Join-Path $OutDir "matrix.md")
facet matrix $OutDir --pattern "*_v2_fp16_vs_*.html" --format html --out (Join-Path $OutDir "matrix.html")
Write-Host "==> Done! Copy $OutDir\*.md and $OutDir\*.html to results/v0.30/ and push." -ForegroundColor Green
