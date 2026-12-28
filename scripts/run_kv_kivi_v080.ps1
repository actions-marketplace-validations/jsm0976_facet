<#
.SYNOPSIS
  facet v0.8.0 KV-Cache INT4 collapse recovery benchmark (KIVI per-channel Key + attention sink).
  Reuses v0.70 long_ctx and v0.30 60q v2 FP16 baselines.
#>

param(
    [string]$OutDir = "runs/v0.80",
    [string]$LongCtxPrompts = "examples/ko_longctx_v1.jsonl",
    [string]$V2Prompts = "examples/ko_diagnostic_v2.jsonl"
)

$ErrorActionPreference = "Stop"
if (-not $env:USE_HUB_KERNELS) { $env:USE_HUB_KERNELS = "NO" }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Run-KvMode {
    param(
        [string]$Model,
        [string]$Prefix,
        [string]$Prompts,
        [string]$BaseTrace,
        [string]$Label,
        [string]$Precision,
        [string]$KvMode,
        [int]$MaxNewTokens
    )
    $free = Join-Path $OutDir "${Prefix}_${Label}_free.jsonl"
    $tf = Join-Path $OutDir "${Prefix}_${Label}_tf.jsonl"
    $score = Join-Path $OutDir "${Prefix}_${Label}_score.md"
    $cmpMd = Join-Path $OutDir "${Prefix}_fp16_vs_${Label}.md"
    $cmpHtml = Join-Path $OutDir "${Prefix}_fp16_vs_${Label}.html"

    if (-not (Test-Path $free)) {
        Write-Host "==> [$Prefix] $Label free-gen ($Precision + kv=$KvMode)" -ForegroundColor Yellow
        facet run-hf --model $Model --prompts $Prompts --precision $Precision --kv-cache $KvMode --max-new-tokens $MaxNewTokens --out $free
        if ($LASTEXITCODE -ne 0) { throw "$Prefix $Label free failed" }
    }
    facet score $free --prompts $Prompts --out $score
    if (-not (Test-Path $tf)) {
        Write-Host "==> [$Prefix] $Label teacher-forced ($Precision + kv=$KvMode)" -ForegroundColor Cyan
        facet run-hf --model $Model --prompts $Prompts --precision $Precision --kv-cache $KvMode --teacher-forcing-from $BaseTrace --out $tf
        if ($LASTEXITCODE -ne 0) { throw "$Prefix $Label tf failed" }
    }
    facet compare $BaseTrace $tf --label-a fp16 --label-b $Label --out $cmpMd
    facet xray $BaseTrace $tf --label-a fp16 --label-b $Label --title "facet KV X-ray — $Prefix (FP16 vs $Label)" --out $cmpHtml
}

# --- 1. Qwen2.5-3B long_ctx (18q) ---
$QModel = "Qwen/Qwen2.5-3B-Instruct"
$QLcBase = "runs/v0.70/qwen-3b_longctx_fp16.jsonl"
foreach ($spec in @(
    @("kv_int4_sink", "fp16", "int4_sink"),
    @("kv_int4_kivi", "fp16", "int4_kivi"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink"),
    @("nf4_kv_int4_kivi_sink", "nf4", "int4_kivi_sink")
)) {
    Run-KvMode -Model $QModel -Prefix "qwen-3b_longctx" -Prompts $LongCtxPrompts -BaseTrace $QLcBase -Label $spec[0] -Precision $spec[1] -KvMode $spec[2] -MaxNewTokens 32
}
facet recovery --baseline $QLcBase --prompts $LongCtxPrompts `
    --title "facet v0.80 Long-Context KIVI Recovery — Qwen/Qwen2.5-3B-Instruct" `
    --run "fp16+kv_int4=runs/v0.70/qwen-3b_longctx_kv_int4_tf.jsonl,runs/v0.70/qwen-3b_longctx_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_sink=$OutDir/qwen-3b_longctx_kv_int4_sink_tf.jsonl,$OutDir/qwen-3b_longctx_kv_int4_sink_free.jsonl" `
    --run "fp16+kv_int4_kivi=$OutDir/qwen-3b_longctx_kv_int4_kivi_tf.jsonl,$OutDir/qwen-3b_longctx_kv_int4_kivi_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/qwen-3b_longctx_kv_int4_kivi_sink_tf.jsonl,$OutDir/qwen-3b_longctx_kv_int4_kivi_sink_free.jsonl" `
    --run "nf4+kv_int4_kivi_sink=$OutDir/qwen-3b_longctx_nf4_kv_int4_kivi_sink_tf.jsonl,$OutDir/qwen-3b_longctx_nf4_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "qwen-3b_longctx_kivi_recovery.md")

# --- 2. Qwen2.5-3B 60q v2 ---
$QV2Base = "runs/v0.30/qwen2-5-3b-instruct_v2_fp16.jsonl"
foreach ($spec in @(
    @("kv_int4_sink", "fp16", "int4_sink"),
    @("kv_int4_kivi", "fp16", "int4_kivi"),
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink"),
    @("nf4_kv_int4_kivi_sink", "nf4", "int4_kivi_sink")
)) {
    Run-KvMode -Model $QModel -Prefix "qwen-3b_v2" -Prompts $V2Prompts -BaseTrace $QV2Base -Label $spec[0] -Precision $spec[1] -KvMode $spec[2] -MaxNewTokens 64
}
facet recovery --baseline $QV2Base --prompts $V2Prompts `
    --title "facet v0.80 60q v2 KIVI Recovery — Qwen/Qwen2.5-3B-Instruct" `
    --run "fp16+kv_int4=runs/v0.70/qwen-3b_v2_kv_int4_tf.jsonl,runs/v0.70/qwen-3b_v2_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_sink=$OutDir/qwen-3b_v2_kv_int4_sink_tf.jsonl,$OutDir/qwen-3b_v2_kv_int4_sink_free.jsonl" `
    --run "fp16+kv_int4_kivi=$OutDir/qwen-3b_v2_kv_int4_kivi_tf.jsonl,$OutDir/qwen-3b_v2_kv_int4_kivi_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/qwen-3b_v2_kv_int4_kivi_sink_tf.jsonl,$OutDir/qwen-3b_v2_kv_int4_kivi_sink_free.jsonl" `
    --run "nf4+kv_int4_kivi_sink=$OutDir/qwen-3b_v2_nf4_kv_int4_kivi_sink_tf.jsonl,$OutDir/qwen-3b_v2_nf4_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "qwen-3b_v2_kivi_recovery.md")

# --- 3. EXAONE-3.5-2.4B 60q v2 ---
$EModel = "LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct"
$EV2Base = "runs/v0.30/exaone-3-5-2-4b-instruct_v2_fp16.jsonl"
foreach ($spec in @(
    @("kv_int4_kivi_sink", "fp16", "int4_kivi_sink"),
    @("nf4_kv_int4_kivi_sink", "nf4", "int4_kivi_sink")
)) {
    Run-KvMode -Model $EModel -Prefix "exaone-2-4b_v2" -Prompts $V2Prompts -BaseTrace $EV2Base -Label $spec[0] -Precision $spec[1] -KvMode $spec[2] -MaxNewTokens 64
}
facet recovery --baseline $EV2Base --prompts $V2Prompts `
    --title "facet v0.80 60q v2 KIVI Recovery — LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct" `
    --run "fp16+kv_int4=runs/v0.70/exaone-2-4b_v2_kv_int4_tf.jsonl,runs/v0.70/exaone-2-4b_v2_kv_int4_free.jsonl" `
    --run "fp16+kv_int4_kivi_sink=$OutDir/exaone-2-4b_v2_kv_int4_kivi_sink_tf.jsonl,$OutDir/exaone-2-4b_v2_kv_int4_kivi_sink_free.jsonl" `
    --run "nf4+kv_int4=runs/v0.70/exaone-2-4b_v2_nf4_kv_int4_tf.jsonl,runs/v0.70/exaone-2-4b_v2_nf4_kv_int4_free.jsonl" `
    --run "nf4+kv_int4_kivi_sink=$OutDir/exaone-2-4b_v2_nf4_kv_int4_kivi_sink_tf.jsonl,$OutDir/exaone-2-4b_v2_nf4_kv_int4_kivi_sink_free.jsonl" `
    --out (Join-Path $OutDir "exaone-2-4b_v2_kivi_recovery.md")

Write-Host "==> ALL v0.80 KIVI KV-CACHE BENCHMARKS COMPLETE" -ForegroundColor Green
