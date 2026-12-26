<#
.SYNOPSIS
  Run facet real GPU quantization experiments on Windows desktop (RTX 4070 SUPER 12GB).

.EXAMPLES
  # Quick 12-prompt smoke test on Qwen2.5-3B-Instruct
  .\scripts\run_desktop_suite.ps1 -Quick

  # Full 180-prompt Korean 6-axis suite across EXAONE-3.5-2.4B + Qwen2.5-3B
  .\scripts\run_desktop_suite.ps1
#>

param(
    [switch]$Quick,
    [string]$OutDir = "runs",
    [string[]]$Models = @(
        "LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct",
        "Qwen/Qwen2.5-3B-Instruct"
    ),
    [string[]]$QuantModes = @("int8", "nf4"),
    [int]$MaxNewTokens = 64
)

$ErrorActionPreference = "Stop"
# Disable HF Hub kernels (e.g. liger-kernels requiring triton, unavailable on Windows)
if (-not $env:USE_HUB_KERNELS) { $env:USE_HUB_KERNELS = "NO" }

$Prompts = if ($Quick) { "examples/ko_diagnostic_seed.jsonl" } else { "examples/ko_diagnostic_v1.jsonl" }
$Tag = if ($Quick) { "seed" } else { "v1" }

Write-Host "==> Validating prompt suite: $Prompts" -ForegroundColor Cyan
facet validate $Prompts
if ($LASTEXITCODE -ne 0) { throw "Prompt validation failed." }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

foreach ($Model in $Models) {
    $Slug = ($Model.Split("/")[-1]).ToLower() -replace "[^a-z0-9]+", "-"
    $BaseOut = Join-Path $OutDir "${Slug}_${Tag}_fp16.jsonl"
    $ExtraArgs = @()

    Write-Host "`n==> [$Model] Baseline FP16 greedy run -> $BaseOut" -ForegroundColor Green
    facet run-hf `
        --model $Model `
        --prompts $Prompts `
        --precision fp16 `
        --max-new-tokens $MaxNewTokens `
        @ExtraArgs `
        --out $BaseOut
    if ($LASTEXITCODE -ne 0) { throw "FP16 run failed for $Model" }

    facet score $BaseOut --prompts $Prompts --out (Join-Path $OutDir "${Slug}_${Tag}_fp16_score.md")

    foreach ($Mode in $QuantModes) {
        $FreeOut = Join-Path $OutDir "${Slug}_${Tag}_${Mode}_free.jsonl"
        $TfOut = Join-Path $OutDir "${Slug}_${Tag}_${Mode}_tf.jsonl"
        $CmpMd = Join-Path $OutDir "${Slug}_${Tag}_fp16_vs_${Mode}.md"
        $XrayHtml = Join-Path $OutDir "${Slug}_${Tag}_fp16_vs_${Mode}.html"

        # 1. Free-generation run for real accuracy drop (pass@1)
        Write-Host "`n==> [$Model] $Mode free-gen run (accuracy) -> $FreeOut" -ForegroundColor Yellow
        facet run-hf `
            --model $Model `
            --prompts $Prompts `
            --precision $Mode `
            --max-new-tokens $MaxNewTokens `
            @ExtraArgs `
            --out $FreeOut
        if ($LASTEXITCODE -ne 0) { throw "$Mode free-gen failed for $Model" }
        facet score $FreeOut --prompts $Prompts --out (Join-Path $OutDir "${Slug}_${Tag}_${Mode}_score.md")

        # 2. Teacher-forced aligned run for exact token-level KL / JS / Top-1 flips
        Write-Host "`n==> [$Model] $Mode teacher-forced run (aligned KL/JS) -> $TfOut" -ForegroundColor Yellow
        facet run-hf `
            --model $Model `
            --prompts $Prompts `
            --precision $Mode `
            --teacher-forcing-from $BaseOut `
            @ExtraArgs `
            --out $TfOut
        if ($LASTEXITCODE -ne 0) { throw "$Mode teacher-forced run failed for $Model" }

        facet compare $BaseOut $TfOut --label-a fp16 --label-b $Mode --out $CmpMd
        facet xray $BaseOut $TfOut --label-a fp16 --label-b $Mode `
            --title "facet X-ray — $Model (FP16 vs $Mode)" `
            --out $XrayHtml
    }
}

Write-Host "`n==> Done! Inspect reports and interactive X-ray HTMLs inside: $OutDir" -ForegroundColor Cyan
