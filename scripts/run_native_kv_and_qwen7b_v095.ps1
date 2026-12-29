<#
.SYNOPSIS
  facet v0.9.5 Part A (native llama.cpp KV-cache VRAM+KL) & Part B (official same-source Qwen2.5-7B-GGUF).
#>

param(
    [string]$BinDir = "runs/llama-bin",
    [string]$GgufDir = "runs/gguf",
    [string]$OutDir = "runs/v0.95",
    [int]$Port = 18085
)

$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Srv = Join-Path (Resolve-Path $BinDir) "llama-server.exe"
$Url = "http://127.0.0.1:$Port"

# Detect exact Flash Attention flag syntax in this llama.cpp build
$helpTxt = (& $Srv --help 2>&1) -join "`n"
$faArgs = if ($helpTxt -match '--flash-attn[^\n]*\[on\|off\|auto\]' -or $helpTxt -match '-fa \[on\|off') {
    @("-fa", "on")
} elseif ($helpTxt -match '-fa,') {
    @("-fa")
} else {
    @("-fa", "on")
}
Write-Host "Using Flash-Attn args: $($faArgs -join ' ')" -ForegroundColor DarkGray

function Get-UsedVramMb {
    $line = (nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | Select-Object -First 1).Trim()
    return [double]$line
}

function Invoke-WithLlamaServer {
    param(
        [string]$ModelPath,
        [string]$Tag,
        [int]$Ngl,
        [int]$CtxSize,
        [string[]]$ExtraArgs = @(),
        [scriptblock]$Action
    )
    $beforeMb = Get-UsedVramMb
    $outLog = Join-Path $OutDir "srv_${Tag}.out"
    $errLog = Join-Path $OutDir "srv_${Tag}.err"
    $argList = @("-m", "`"$ModelPath`"", "-ngl", "$Ngl", "--port", "$Port", "-c", "$CtxSize", "--host", "127.0.0.1") + $ExtraArgs
    $proc = Start-Process -FilePath $Srv `
        -ArgumentList $argList `
        -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput $outLog -RedirectStandardError $errLog
    try {
        $ready = $false
        for ($i = 0; $i -lt 120; $i++) {
            Start-Sleep -Seconds 1
            if ($proc.HasExited) { throw "llama-server exited early for $Tag (ngl=$Ngl, see $errLog)" }
            try {
                $h = Invoke-RestMethod -Uri "$Url/health" -TimeoutSec 2
                if ($h.status -eq "ok") { $ready = $true; break }
            } catch {}
        }
        if (-not $ready) { throw "llama-server timed out for $Tag (ngl=$Ngl)" }
        Start-Sleep -Seconds 1
        $afterMb = Get-UsedVramMb
        $vramMb = [math]::Max(0.0, [math]::Round($afterMb - $beforeMb, 1))
        Write-Host "    server ready ($Tag, ngl=$Ngl, c=$CtxSize) est VRAM delta = ${vramMb} MB" -ForegroundColor DarkGray
        & $Action $vramMb
    } finally {
        if ($proc -and -not $proc.HasExited) {
            Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
            Start-Sleep -Seconds 2
        }
    }
}

# === Part A: Real Native llama.cpp KV-Cache Quantization (-c 8192) ===
function Run-NativeKv {
    param(
        [string]$Prefix,
        [string]$ModelLabel,
        [string]$ModelFile
    )
    $mpath = Join-Path $GgufDir $ModelFile
    $baseOut = Join-Path $OutDir "${Prefix}_native_kv_f16.jsonl"
    if (-not (Test-Path $baseOut)) {
        Write-Host "`n==> [$Prefix Native KV] f16 baseline (-c 8192)" -ForegroundColor Green
        Invoke-WithLlamaServer -ModelPath $mpath -Tag "${Prefix}_kv_f16" -Ngl 99 -CtxSize 8192 -ExtraArgs ($faArgs + @("-ctk", "f16", "-ctv", "f16")) -Action {
            param($vram)
            facet run-api --base-url $Url --model $ModelLabel --precision kv_f16 --prompts ko_longctx --max-new-tokens 32 --vram-mb $vram --timeout 300 --out $baseOut
            if ($LASTEXITCODE -ne 0) { throw "$Prefix kv_f16 failed" }
        }
    }
    facet score $baseOut --prompts ko_longctx --out (Join-Path $OutDir "${Prefix}_native_kv_f16_score.md")

    foreach ($kv in @("q8_0", "q4_0")) {
        $lbl = "kv_${kv}"
        $free = Join-Path $OutDir "${Prefix}_native_${lbl}_free.jsonl"
        $tf = Join-Path $OutDir "${Prefix}_native_${lbl}_tf.jsonl"
        if (-not (Test-Path $free) -or -not (Test-Path $tf)) {
            Write-Host "`n==> [$Prefix Native KV] $lbl (-c 8192 -ctk $kv -ctv $kv)" -ForegroundColor Yellow
            Invoke-WithLlamaServer -ModelPath $mpath -Tag "${Prefix}_${lbl}" -Ngl 99 -CtxSize 8192 -ExtraArgs ($faArgs + @("-ctk", $kv, "-ctv", $kv)) -Action {
                param($vram)
                if (-not (Test-Path $free)) {
                    facet run-api --base-url $Url --model $ModelLabel --precision $lbl --prompts ko_longctx --max-new-tokens 32 --vram-mb $vram --timeout 300 --out $free
                    if ($LASTEXITCODE -ne 0) { throw "$Prefix $lbl free failed" }
                }
                facet score $free --prompts ko_longctx --out (Join-Path $OutDir "${Prefix}_native_${lbl}_score.md")
                if (-not (Test-Path $tf)) {
                    facet run-api --base-url $Url --model $ModelLabel --precision $lbl --prompts ko_longctx --teacher-forcing-from $baseOut --vram-mb $vram --timeout 300 --out $tf
                    if ($LASTEXITCODE -ne 0) { throw "$Prefix $lbl tf failed" }
                }
            }
        }
        facet compare $baseOut $tf --label-a kv_f16 --label-b $lbl --out (Join-Path $OutDir "${Prefix}_native_kv_f16_vs_${lbl}.md")
        facet xray $baseOut $tf --label-a kv_f16 --label-b $lbl --title "facet Native KV X-ray — $Prefix (f16 vs $kv)" --out (Join-Path $OutDir "${Prefix}_native_kv_f16_vs_${lbl}.html")
    }
    facet recovery --baseline $baseOut --prompts ko_longctx `
        --title "facet v0.95 Native llama.cpp KV-Cache — $ModelLabel (-c 8192)" `
        --run "kv_f16=$baseOut,$baseOut" `
        --run "kv_q8_0=$OutDir/${Prefix}_native_kv_q8_0_tf.jsonl,$OutDir/${Prefix}_native_kv_q8_0_free.jsonl" `
        --run "kv_q4_0=$OutDir/${Prefix}_native_kv_q4_0_tf.jsonl,$OutDir/${Prefix}_native_kv_q4_0_free.jsonl" `
        --out (Join-Path $OutDir "${Prefix}_native_kv_recovery.md")
}

# EXAONE-3.5-2.4B uses head_dim=80 (not divisible by llama.cpp block size 32); log & continue cleanly.
try {
    Run-NativeKv -Prefix "exaone-2-4b" -ModelLabel "LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF" -ModelFile "EXAONE-3.5-2.4B-Instruct-Q8_0.gguf"
} catch {
    Write-Host "    SKIPPED exaone-2-4b native KV quant (expected head_dim=80 constraint): $_" -ForegroundColor DarkYellow
}
Run-NativeKv -Prefix "qwen-3b" -ModelLabel "Qwen/Qwen2.5-3B-Instruct-GGUF" -ModelFile "qwen2.5-3b-instruct-q8_0.gguf"

facet diagnose --from-report (Join-Path $OutDir "qwen-3b_native_kv_f16_vs_kv_q4_0.html") `
    --title "facet Diagnosis — Qwen2.5-3B Native llama.cpp KV q4_0" `
    --out (Join-Path $OutDir "qwen-3b_native_kv_q4_0_diagnose.md")

# === Part B: Official Same-Source Qwen2.5-7B-Instruct-GGUF (ko_v2 60q) ===
$QPrefix = "qwen-7b-official-gguf"
$QLabel = "Qwen/Qwen2.5-7B-Instruct-GGUF"
$QBase = Join-Path $OutDir "${QPrefix}_v2_fp16.jsonl"
if (-not (Test-Path $QBase)) {
    Write-Host "`n==> [$QPrefix] FP16 baseline (ngl=16, c=2048)" -ForegroundColor Green
    Invoke-WithLlamaServer -ModelPath (Join-Path $GgufDir "qwen2.5-7b-instruct-fp16-00001-of-00004.gguf") -Tag "${QPrefix}_fp16" -Ngl 16 -CtxSize 2048 -Action {
        param($vram)
        facet run-api --base-url $Url --model $QLabel --precision fp16 --prompts ko_v2 --max-new-tokens 64 --vram-mb $vram --timeout 300 --out $QBase
        if ($LASTEXITCODE -ne 0) { throw "$QPrefix fp16 failed" }
    }
}
facet score $QBase --prompts ko_v2 --out (Join-Path $OutDir "${QPrefix}_v2_fp16_score.md")

foreach ($item in @(
    @("q8_0", "qwen2.5-7b-instruct-q8_0-00001-of-00003.gguf"),
    @("q4_k_m", "qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf")
)) {
    $q = $item[0]; $fname = $item[1]
    $mpath = Join-Path $GgufDir $fname
    $free = Join-Path $OutDir "${QPrefix}_v2_${q}_free.jsonl"
    $tf = Join-Path $OutDir "${QPrefix}_v2_${q}_tf.jsonl"
    if (-not (Test-Path $free) -or -not (Test-Path $tf)) {
        Write-Host "`n==> [$QPrefix] $q ($fname)" -ForegroundColor Yellow
        $ok = $false
        foreach ($tn in @(99, 28, 22)) {
            try {
                Invoke-WithLlamaServer -ModelPath $mpath -Tag "${QPrefix}_${q}" -Ngl $tn -CtxSize 2048 -Action {
                    param($vram)
                    if (-not (Test-Path $free)) {
                        facet run-api --base-url $Url --model $QLabel --precision $q --prompts ko_v2 --max-new-tokens 64 --vram-mb $vram --timeout 300 --out $free
                        if ($LASTEXITCODE -ne 0) { throw "$QPrefix $q free failed" }
                    }
                    facet score $free --prompts ko_v2 --out (Join-Path $OutDir "${QPrefix}_v2_${q}_score.md")
                    if (-not (Test-Path $tf)) {
                        facet run-api --base-url $Url --model $QLabel --precision $q --prompts ko_v2 --teacher-forcing-from $QBase --vram-mb $vram --timeout 300 --out $tf
                        if ($LASTEXITCODE -ne 0) { throw "$QPrefix $q tf failed" }
                    }
                }
                $ok = $true; break
            } catch {
                Write-Host "    WARN: $QPrefix $q failed at ngl=$tn : $_" -ForegroundColor Red
                Start-Sleep -Seconds 3
            }
        }
        if (-not $ok) { throw "All ngl attempts failed for $QPrefix $q" }
    }
    facet compare $QBase $tf --label-a fp16 --label-b $q --out (Join-Path $OutDir "${QPrefix}_v2_fp16_vs_${q}.md")
    facet xray $QBase $tf --label-a fp16 --label-b $q --title "facet Official GGUF X-ray — Qwen2.5-7B (FP16 vs $q)" --out (Join-Path $OutDir "${QPrefix}_v2_fp16_vs_${q}.html")
}

facet recovery --baseline $QBase --prompts ko_v2 `
    --title "facet v0.95 Official Same-Source GGUF — Qwen/Qwen2.5-7B-Instruct-GGUF" `
    --run "q8_0=$OutDir/${QPrefix}_v2_q8_0_tf.jsonl,$OutDir/${QPrefix}_v2_q8_0_free.jsonl" `
    --run "q4_k_m=$OutDir/${QPrefix}_v2_q4_k_m_tf.jsonl,$OutDir/${QPrefix}_v2_q4_k_m_free.jsonl" `
    --out (Join-Path $OutDir "${QPrefix}_recovery.md")

Write-Host "==> NATIVE KV + OFFICIAL QWEN-7B GGUF v0.95 COMPLETE" -ForegroundColor Green
