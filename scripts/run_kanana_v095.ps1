<#
.SYNOPSIS
  facet v0.9.5 Part C — 3rd architecture sweep: kakaocorp/kanana-nano-2.1b-instruct (Llama-3 Korean-native).
#>

param(
    [string]$Model = "kakaocorp/kanana-nano-2.1b-instruct",
    [string]$Prefix = "kanana-2-1b",
    [string]$OutDir = "runs/v0.95"
)

$ErrorActionPreference = "Stop"
if (-not $env:USE_HUB_KERNELS) { $env:USE_HUB_KERNELS = "NO" }
$env:PYTHONUNBUFFERED = "1"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Run-Pair {
    param(
        [string]$Suite,
        [string]$Tag,
        [string]$BaseTrace,
        [string]$Label,
        [string]$Precision,
        [string]$KvMode,
        [int]$MaxNewTokens
    )
    $free = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_free.jsonl"
    $tf = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_tf.jsonl"
    $score = Join-Path $OutDir "${Prefix}_${Tag}_${Label}_score.md"
    $cmpMd = Join-Path $OutDir "${Prefix}_${Tag}_fp16_vs_${Label}.md"
    $cmpHtml = Join-Path $OutDir "${Prefix}_${Tag}_fp16_vs_${Label}.html"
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
    facet xray $BaseTrace $tf --label-a fp16 --label-b $Label --title "facet X-ray — $Prefix $Tag (FP16 vs $Label)" --out $cmpHtml
    facet diagnose --from-report $cmpHtml --title "facet Diagnosis — $Prefix $Tag ($Label)" --out $diagMd
}

# --- 1. ko_v2 (60q) ---
$v2Base = Join-Path $OutDir "${Prefix}_v2_fp16.jsonl"
if (-not (Test-Path $v2Base)) {
    Write-Host "==> [$Prefix/v2] FP16 baseline" -ForegroundColor Green
    facet run-hf --model $Model --prompts ko_v2 --precision fp16 --max-new-tokens 64 --out $v2Base
    if ($LASTEXITCODE -ne 0) { throw "$Prefix v2 fp16 failed" }
}
facet score $v2Base --prompts ko_v2 --out (Join-Path $OutDir "${Prefix}_v2_fp16_score.md")

foreach ($spec in @(
    @("int8", "int8", "none"),
    @("nf4", "nf4", "none"),
    @("kv_int4", "fp16", "int4"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink")
)) {
    Run-Pair -Suite "ko_v2" -Tag "v2" -BaseTrace $v2Base -Label $spec[0] -Precision $spec[1] -KvMode $spec[2] -MaxNewTokens 64
}

facet recovery --baseline $v2Base --prompts ko_v2 `
    --title "facet v0.95 60q v2 Recovery — $Model" `
    --run "int8=$OutDir/${Prefix}_v2_int8_tf.jsonl,$OutDir/${Prefix}_v2_int8_free.jsonl" `
    --run "nf4=$OutDir/${Prefix}_v2_nf4_tf.jsonl,$OutDir/${Prefix}_v2_nf4_free.jsonl" `
    --run "fp16+kv_int4=$OutDir/${Prefix}_v2_kv_int4_tf.jsonl,$OutDir/${Prefix}_v2_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/${Prefix}_v2_kv_int4_kivi_sink_tf.jsonl,$OutDir/${Prefix}_v2_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "${Prefix}_v2_recovery.md")

# --- 2. ko_longctx (18q) ---
$lcBase = Join-Path $OutDir "${Prefix}_longctx_fp16.jsonl"
if (-not (Test-Path $lcBase)) {
    Write-Host "==> [$Prefix/longctx] FP16 baseline" -ForegroundColor Green
    facet run-hf --model $Model --prompts ko_longctx --precision fp16 --max-new-tokens 32 --out $lcBase
    if ($LASTEXITCODE -ne 0) { throw "$Prefix longctx fp16 failed" }
}
facet score $lcBase --prompts ko_longctx --out (Join-Path $OutDir "${Prefix}_longctx_fp16_score.md")

foreach ($spec in @(
    @("kv_int4", "fp16", "int4"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink")
)) {
    Run-Pair -Suite "ko_longctx" -Tag "longctx" -BaseTrace $lcBase -Label $spec[0] -Precision $spec[1] -KvMode $spec[2] -MaxNewTokens 32
}

facet recovery --baseline $lcBase --prompts ko_longctx `
    --title "facet v0.95 Long-Context KV-Cache — $Model" `
    --run "fp16+kv_int4=$OutDir/${Prefix}_longctx_kv_int4_tf.jsonl,$OutDir/${Prefix}_longctx_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/${Prefix}_longctx_kv_int4_kivi_sink_tf.jsonl,$OutDir/${Prefix}_longctx_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "${Prefix}_longctx_kv_recovery.md")

# --- 3. Layer sensitivity scan (blocks preset, NF4, 24 prompts) ---
Write-Host "==> [$Prefix] layer-scan (blocks, nf4, 24 prompts)" -ForegroundColor Magenta
facet layer-scan --model $Model --baseline $v2Base --preset blocks --precision nf4 --max-prompts 24 `
    --out (Join-Path $OutDir "${Prefix}_layer_scan.md") `
    --json-out (Join-Path $OutDir "${Prefix}_layer_scan.json")
if ($LASTEXITCODE -ne 0) { throw "$Prefix layer-scan failed" }

Write-Host "==> KANANA v0.95 SWEEP COMPLETE" -ForegroundColor Green
