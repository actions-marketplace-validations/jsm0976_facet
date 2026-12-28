<#
.SYNOPSIS
  facet v0.6.0 real GGUF & llama-imatrix benchmark runner via `facet run-api`.
  Expects `llama.cpp` binaries in `runs/llama-bin/` and GGUFs in `runs/gguf/`.
#>

param(
    [string]$BinDir = "runs/llama-bin",
    [string]$GgufDir = "runs/gguf",
    [string]$OutDir = "runs/v0.60",
    [string]$Prompts = "examples/ko_diagnostic_v2.jsonl",
    [int]$Port = 18080,
    [int]$MaxNewTokens = 64
)

$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Srv = Join-Path (Resolve-Path $BinDir) "llama-server.exe"
$Url = "http://127.0.0.1:$Port"

function Get-UsedVramMb {
    $line = (nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | Select-Object -First 1).Trim()
    return [double]$line
}

function Invoke-WithLlamaServer {
    param(
        [string]$ModelPath,
        [string]$Tag,
        [scriptblock]$Action
    )
    $beforeMb = Get-UsedVramMb
    $outLog = Join-Path $OutDir "srv_${Tag}.out"
    $errLog = Join-Path $OutDir "srv_${Tag}.err"
    $proc = Start-Process -FilePath $Srv `
        -ArgumentList "-m `"$ModelPath`" -ngl 99 --port $Port -c 4096 --host 127.0.0.1" `
        -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput $outLog -RedirectStandardError $errLog
    try {
        $ready = $false
        for ($i = 0; $i -lt 60; $i++) {
            Start-Sleep -Seconds 1
            if ($proc.HasExited) { throw "llama-server exited early for $Tag (see $errLog)" }
            try {
                $h = Invoke-RestMethod -Uri "$Url/health" -TimeoutSec 2
                if ($h.status -eq "ok") { $ready = $true; break }
            } catch {}
        }
        if (-not $ready) { throw "llama-server timed out for $Tag" }
        Start-Sleep -Seconds 1
        $afterMb = Get-UsedVramMb
        $vramMb = [math]::Max(0.0, [math]::Round($afterMb - $beforeMb, 1))
        Write-Host "    server ready ($Tag) est VRAM delta = ${vramMb} MB" -ForegroundColor DarkGray
        & $Action $vramMb
    } finally {
        if ($proc -and -not $proc.HasExited) {
            Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
            Start-Sleep -Seconds 2
        }
    }
}

# --- 1. EXAONE-3.5-2.4B-Instruct GGUF ---
$EBase = Join-Path $OutDir "exaone-2-4b-gguf_v2_bf16.jsonl"
$EModel = "LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF"
Write-Host "`n==> [EXAONE-2.4B GGUF] BF16 baseline" -ForegroundColor Green
Invoke-WithLlamaServer -ModelPath (Join-Path $GgufDir "EXAONE-3.5-2.4B-Instruct-BF16.gguf") -Tag "exaone_bf16" -Action {
    param($vram)
    facet run-api --base-url $Url --model $EModel --precision bf16 --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --out $EBase
    if ($LASTEXITCODE -ne 0) { throw "EXAONE BF16 failed" }
    facet score $EBase --prompts $Prompts --out (Join-Path $OutDir "exaone-2-4b-gguf_v2_bf16_score.md")
}

$EQuants = @(
    @("q8_0", "EXAONE-3.5-2.4B-Instruct-Q8_0.gguf"),
    @("q5_k_m", "EXAONE-3.5-2.4B-Instruct-Q5_K_M.gguf"),
    @("q4_k_m", "EXAONE-3.5-2.4B-Instruct-Q4_K_M.gguf"),
    @("iq4_xs_none", "EXAONE-2.4B-IQ4_XS-none.gguf"),
    @("iq4_xs_en", "EXAONE-2.4B-IQ4_XS-en.gguf"),
    @("iq4_xs_ko", "EXAONE-2.4B-IQ4_XS-ko.gguf"),
    @("iq4_xs_ko_en", "EXAONE-2.4B-IQ4_XS-ko_en.gguf")
)
foreach ($item in $EQuants) {
    $q = $item[0]; $fname = $item[1]
    $mpath = Join-Path $GgufDir $fname
    if (-not (Test-Path $mpath)) { continue }
    Write-Host "`n==> [EXAONE-2.4B GGUF] $q ($fname)" -ForegroundColor Yellow
    Invoke-WithLlamaServer -ModelPath $mpath -Tag "exaone_$q" -Action {
        param($vram)
        $free = Join-Path $OutDir "exaone-2-4b-gguf_v2_${q}_free.jsonl"
        $tf = Join-Path $OutDir "exaone-2-4b-gguf_v2_${q}_tf.jsonl"
        facet run-api --base-url $Url --model $EModel --precision $q --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --out $free
        if ($LASTEXITCODE -ne 0) { throw "EXAONE $q free failed" }
        facet score $free --prompts $Prompts --out (Join-Path $OutDir "exaone-2-4b-gguf_v2_${q}_score.md")
        facet run-api --base-url $Url --model $EModel --precision $q --prompts $Prompts --teacher-forcing-from $EBase --vram-mb $vram --out $tf
        if ($LASTEXITCODE -ne 0) { throw "EXAONE $q tf failed" }
        facet compare $EBase $tf --label-a bf16 --label-b $q --out (Join-Path $OutDir "exaone-2-4b-gguf_v2_bf16_vs_${q}.md")
        facet xray $EBase $tf --label-a bf16 --label-b $q --title "facet GGUF X-ray — EXAONE-2.4B (BF16 vs $q)" --out (Join-Path $OutDir "exaone-2-4b-gguf_v2_bf16_vs_${q}.html")
    }
}

# --- 2. Qwen2.5-3B-Instruct GGUF ---
$QBase = Join-Path $OutDir "qwen-3b-gguf_v2_fp16.jsonl"
$QModel = "Qwen/Qwen2.5-3B-Instruct-GGUF"
Write-Host "`n==> [Qwen2.5-3B GGUF] FP16 baseline" -ForegroundColor Green
Invoke-WithLlamaServer -ModelPath (Join-Path $GgufDir "qwen2.5-3b-instruct-fp16-00001-of-00002.gguf") -Tag "qwen_fp16" -Action {
    param($vram)
    facet run-api --base-url $Url --model $QModel --precision fp16 --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --out $QBase
    if ($LASTEXITCODE -ne 0) { throw "Qwen FP16 failed" }
    facet score $QBase --prompts $Prompts --out (Join-Path $OutDir "qwen-3b-gguf_v2_fp16_score.md")
}

$QQuants = @(
    @("q8_0", "qwen2.5-3b-instruct-q8_0.gguf"),
    @("q5_k_m", "qwen2.5-3b-instruct-q5_k_m.gguf"),
    @("q4_k_m", "qwen2.5-3b-instruct-q4_k_m.gguf")
)
foreach ($item in $QQuants) {
    $q = $item[0]; $fname = $item[1]
    $mpath = Join-Path $GgufDir $fname
    if (-not (Test-Path $mpath)) { continue }
    Write-Host "`n==> [Qwen2.5-3B GGUF] $q ($fname)" -ForegroundColor Yellow
    Invoke-WithLlamaServer -ModelPath $mpath -Tag "qwen_$q" -Action {
        param($vram)
        $free = Join-Path $OutDir "qwen-3b-gguf_v2_${q}_free.jsonl"
        $tf = Join-Path $OutDir "qwen-3b-gguf_v2_${q}_tf.jsonl"
        facet run-api --base-url $Url --model $QModel --precision $q --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --out $free
        if ($LASTEXITCODE -ne 0) { throw "Qwen $q free failed" }
        facet score $free --prompts $Prompts --out (Join-Path $OutDir "qwen-3b-gguf_v2_${q}_score.md")
        facet run-api --base-url $Url --model $QModel --precision $q --prompts $Prompts --teacher-forcing-from $QBase --vram-mb $vram --out $tf
        if ($LASTEXITCODE -ne 0) { throw "Qwen $q tf failed" }
        facet compare $QBase $tf --label-a fp16 --label-b $q --out (Join-Path $OutDir "qwen-3b-gguf_v2_fp16_vs_${q}.md")
        facet xray $QBase $tf --label-a fp16 --label-b $q --title "facet GGUF X-ray — Qwen2.5-3B (FP16 vs $q)" --out (Join-Path $OutDir "qwen-3b-gguf_v2_fp16_vs_${q}.html")
    }
}

# --- 3. Build imatrix recovery comparison & unified matrix ---
Write-Host "`n==> Building imatrix recovery & unified GGUF matrix..." -ForegroundColor Cyan
facet recovery --baseline $EBase --prompts $Prompts `
    --title "facet v0.60 imatrix Recovery — EXAONE-2.4B (IQ4_XS)" `
    --run "iq4_xs_none=$OutDir/exaone-2-4b-gguf_v2_iq4_xs_none_tf.jsonl,$OutDir/exaone-2-4b-gguf_v2_iq4_xs_none_free.jsonl" `
    --run "iq4_xs_en=$OutDir/exaone-2-4b-gguf_v2_iq4_xs_en_tf.jsonl,$OutDir/exaone-2-4b-gguf_v2_iq4_xs_en_free.jsonl" `
    --run "iq4_xs_ko=$OutDir/exaone-2-4b-gguf_v2_iq4_xs_ko_tf.jsonl,$OutDir/exaone-2-4b-gguf_v2_iq4_xs_ko_free.jsonl" `
    --run "iq4_xs_ko_en=$OutDir/exaone-2-4b-gguf_v2_iq4_xs_ko_en_tf.jsonl,$OutDir/exaone-2-4b-gguf_v2_iq4_xs_ko_en_free.jsonl" `
    --out (Join-Path $OutDir "exaone-2-4b_imatrix_recovery.md")

facet matrix $OutDir --pattern "*_vs_*.html" --format md --out (Join-Path $OutDir "matrix.md")
facet matrix $OutDir --pattern "*_vs_*.html" --title "facet v0.60 Matrix — Real GGUF & imatrix Comparison" --format html --out (Join-Path $OutDir "matrix.html")
Write-Host "==> ALL GGUF v0.60 BENCHMARKS COMPLETE" -ForegroundColor Green
