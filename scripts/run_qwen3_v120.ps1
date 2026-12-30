<#
.SYNOPSIS
  facet v1.2.0 — Qwen/Qwen3-1.7B reasoning (<think>) collapse sweep across ko_v2, en_v2, code_v1.
#>

param(
    [string]$Model = "Qwen/Qwen3-1.7B",
    [string]$Prefix = "qwen3-1-7b",
    [string]$OutDir = "runs/v1.20",
    [int]$MaxNewTokens = 256
)

$ErrorActionPreference = "Stop"
if (-not $env:USE_HUB_KERNELS) { $env:USE_HUB_KERNELS = "NO" }
$env:PYTHONUNBUFFERED = "1"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Run-Q3Pair {
    param(
        [string]$Suite,
        [string]$Tag,
        [string]$BaseTrace,
        [string]$Label,
        [string]$Precision,
        [string]$KvMode
    )
    $free = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_free.jsonl"
    $tf = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_tf.jsonl"
    $score = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_score.md"
    $cmpMd = Join-Path $OutDir "${Prefix}_${Tag}_fp16_vs_${Label}.md"
    $cmpHtml = Join-Path $OutDir "${Prefix}_${Tag}_fp16_vs_${Label}.html"
    $reasMd = Join-Path $OutDir "${Prefix}_${Tag}_reasoning_${Label}.md"
    $diagMd = Join-Path $OutDir "${Prefix}_${Tag}_diagnose_${Label}.md"

    if (-not (Test-Path $free)) {
        Write-Host "==> [$Prefix/$Tag] $Label free-gen ($Precision, kv=$KvMode)" -ForegroundColor Yellow
        facet run-hf --model $Model --prompts $Suite --precision $Precision --kv-cache $KvMode --max-new-tokens $MaxNewTokens --out $free
        if ($LASTEXITCODE -ne 0) { throw "$Prefix $Tag $Label free failed" }
    }
    facet score $free --prompts $Suite --out $score
    if (-not (Test-Path $tf)) {
        Write-Host "==> [$Prefix/$Tag] $Label teacher-forced ($Precision, kv=$KvMode)" -ForegroundColor Cyan
        facet run-hf --model $Model --prompts $Suite --precision $Precision --kv-cache $KvMode --teacher-forcing-from $BaseTrace --out $tf
        if ($LASTEXITCODE -ne 0) { throw "$Prefix $Tag $Label tf failed" }
    }
    facet compare $BaseTrace $tf --label-a fp16 --label-b $Label --out $cmpMd
    facet xray $BaseTrace $tf --label-a fp16 --label-b $Label --title "facet Qwen3 X-ray — $Tag (FP16 vs $Label)" --out $cmpHtml
    facet reasoning --from-report $cmpHtml --title "facet Reasoning — $Prefix $Tag ($Label)" --out $reasMd
    facet diagnose --from-report $cmpHtml --title "facet Diagnosis — $Prefix $Tag ($Label)" --out $diagMd
}

# --- 1. ko_v2 (60q) ---
$koBase = Join-Path $OutDir "${Prefix}_ko_v2_fp16.jsonl"
if (-not (Test-Path $koBase)) {
    Write-Host "==> [$Prefix/ko_v2] FP16 baseline (max_new_tokens=$MaxNewTokens)" -ForegroundColor Green
    facet run-hf --model $Model --prompts ko_v2 --precision fp16 --max-new-tokens $MaxNewTokens --out $koBase
    if ($LASTEXITCODE -ne 0) { throw "$Prefix ko_v2 fp16 failed" }
}
facet score $koBase --prompts ko_v2 --out (Join-Path $OutDir "${Prefix}_ko_v2_fp16_score.md")

foreach ($spec in @(
    @("int8", "int8", "none"),
    @("nf4", "nf4", "none"),
    @("kv_int4", "fp16", "int4"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink")
)) {
    Run-Q3Pair -Suite "ko_v2" -Tag "ko_v2" -BaseTrace $koBase -Label $spec[0] -Precision $spec[1] -KvMode $spec[2]
}
facet recovery --baseline $koBase --prompts ko_v2 `
    --title "facet v1.2.0 Qwen3-1.7B — ko_v2 Recovery" `
    --run "int8=$OutDir/${Prefix}_ko_v2_int8_tf.jsonl,$OutDir/${Prefix}_ko_v2_int8_free.jsonl" `
    --run "nf4=$OutDir/${Prefix}_ko_v2_nf4_tf.jsonl,$OutDir/${Prefix}_ko_v2_nf4_free.jsonl" `
    --run "fp16+kv_int4=$OutDir/${Prefix}_ko_v2_kv_int4_tf.jsonl,$OutDir/${Prefix}_ko_v2_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/${Prefix}_ko_v2_kv_int4_kivi_sink_tf.jsonl,$OutDir/${Prefix}_ko_v2_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "${Prefix}_ko_v2_recovery.md")

# --- 2. en_v2 (60q) ---
$enBase = Join-Path $OutDir "${Prefix}_en_v2_fp16.jsonl"
if (-not (Test-Path $enBase)) {
    Write-Host "==> [$Prefix/en_v2] FP16 baseline (max_new_tokens=$MaxNewTokens)" -ForegroundColor Green
    facet run-hf --model $Model --prompts en_v2 --precision fp16 --max-new-tokens $MaxNewTokens --out $enBase
    if ($LASTEXITCODE -ne 0) { throw "$Prefix en_v2 fp16 failed" }
}
facet score $enBase --prompts en_v2 --out (Join-Path $OutDir "${Prefix}_en_v2_fp16_score.md")

foreach ($spec in @(
    @("nf4", "nf4", "none"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink")
)) {
    Run-Q3Pair -Suite "en_v2" -Tag "en_v2" -BaseTrace $enBase -Label $spec[0] -Precision $spec[1] -KvMode $spec[2]
}
facet recovery --baseline $enBase --prompts en_v2 `
    --title "facet v1.2.0 Qwen3-1.7B — en_v2 Recovery" `
    --run "nf4=$OutDir/${Prefix}_en_v2_nf4_tf.jsonl,$OutDir/${Prefix}_en_v2_nf4_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/${Prefix}_en_v2_kv_int4_kivi_sink_tf.jsonl,$OutDir/${Prefix}_en_v2_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "${Prefix}_en_v2_recovery.md")

# --- 3. code_v1 (30q) ---
$cdBase = Join-Path $OutDir "${Prefix}_code_v1_fp16.jsonl"
if (-not (Test-Path $cdBase)) {
    Write-Host "==> [$Prefix/code_v1] FP16 baseline (max_new_tokens=$MaxNewTokens)" -ForegroundColor Green
    facet run-hf --model $Model --prompts code_v1 --precision fp16 --max-new-tokens $MaxNewTokens --out $cdBase
    if ($LASTEXITCODE -ne 0) { throw "$Prefix code_v1 fp16 failed" }
}
facet score $cdBase --prompts code_v1 --out (Join-Path $OutDir "${Prefix}_code_v1_fp16_score.md")
Run-Q3Pair -Suite "code_v1" -Tag "code_v1" -BaseTrace $cdBase -Label "nf4" -Precision "nf4" -KvMode "none"

Write-Host "==> QWEN3-1.7B v1.2.0 SWEEP COMPLETE" -ForegroundColor Green
