<#
.SYNOPSIS
  facet v0.8.0 real 7B/7.8B GGUF benchmark runner via `facet run-api`.
  Uses `-c 2048` so 8 GB Q8_0 models fit on RTX 4070 SUPER 12GB (with hybrid fallback).
#>

param(
    [string]$BinDir = "runs/llama-bin",
    [string]$GgufDir = "runs/gguf",
    [string]$OutDir = "runs/v0.80",
    [string]$Prompts = "examples/ko_diagnostic_v2.jsonl",
    [int]$Port = 18082,
    [int]$CtxSize = 2048,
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
        [int]$Ngl,
        [scriptblock]$Action
    )
    $beforeMb = Get-UsedVramMb
    $outLog = Join-Path $OutDir "srv_${Tag}.out"
    $errLog = Join-Path $OutDir "srv_${Tag}.err"
    $proc = Start-Process -FilePath $Srv `
        -ArgumentList "-m `"$ModelPath`" -ngl $Ngl --port $Port -c $CtxSize --host 127.0.0.1" `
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
        Write-Host "    server ready ($Tag, ngl=$Ngl) est VRAM delta = ${vramMb} MB" -ForegroundColor DarkGray
        & $Action $vramMb
    } finally {
        if ($proc -and -not $proc.HasExited) {
            Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
            Start-Sleep -Seconds 2
        }
    }
}

function Run-GgufSuite {
    param(
        [string]$Prefix,
        [string]$ModelLabel,
        [string]$BaseLabel,
        [string]$BaseFile,
        [int]$BaseNgl,
        [array]$Quants
    )
    $baseOut = Join-Path $OutDir "${Prefix}_v2_${BaseLabel}.jsonl"
    $basePath = Join-Path $GgufDir $BaseFile
    if (-not (Test-Path $baseOut)) {
        Write-Host "`n==> [$Prefix] $BaseLabel baseline (ngl=$BaseNgl)" -ForegroundColor Green
        Invoke-WithLlamaServer -ModelPath $basePath -Tag "${Prefix}_${BaseLabel}" -Ngl $BaseNgl -Action {
            param($vram)
            facet run-api --base-url $Url --model $ModelLabel --precision $BaseLabel --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --timeout 300 --out $baseOut
            if ($LASTEXITCODE -ne 0) { throw "$Prefix $BaseLabel failed" }
        }
    }
    facet score $baseOut --prompts $Prompts --out (Join-Path $OutDir "${Prefix}_v2_${BaseLabel}_score.md")

    $recArgs = @()
    foreach ($item in $Quants) {
        $q = $item[0]; $fname = $item[1]; $ngl = [int]$item[2]
        $mpath = Join-Path $GgufDir $fname
        if (-not (Test-Path $mpath)) { Write-Host "  [SKIP] missing $fname" -ForegroundColor DarkYellow; continue }
        $free = Join-Path $OutDir "${Prefix}_v2_${q}_free.jsonl"
        $tf = Join-Path $OutDir "${Prefix}_v2_${q}_tf.jsonl"
        if (-not (Test-Path $free) -or -not (Test-Path $tf)) {
            Write-Host "`n==> [$Prefix] $q ($fname, ngl=$ngl)" -ForegroundColor Yellow
            $tryNgls = if ($ngl -eq 99) { @(99, 28, 22) } else { @($ngl) }
            $ok = $false
            foreach ($tn in $tryNgls) {
                try {
                    Invoke-WithLlamaServer -ModelPath $mpath -Tag "${Prefix}_${q}" -Ngl $tn -Action {
                        param($vram)
                        if (-not (Test-Path $free)) {
                            facet run-api --base-url $Url --model $ModelLabel --precision $q --prompts $Prompts --max-new-tokens $MaxNewTokens --vram-mb $vram --timeout 300 --out $free
                            if ($LASTEXITCODE -ne 0) { throw "$Prefix $q free failed" }
                        }
                        facet score $free --prompts $Prompts --out (Join-Path $OutDir "${Prefix}_v2_${q}_score.md")
                        if (-not (Test-Path $tf)) {
                            facet run-api --base-url $Url --model $ModelLabel --precision $q --prompts $Prompts --teacher-forcing-from $baseOut --vram-mb $vram --timeout 300 --out $tf
                            if ($LASTEXITCODE -ne 0) { throw "$Prefix $q tf failed" }
                        }
                    }
                    $ok = $true
                    break
                } catch {
                    Write-Host "    WARN: $Prefix $q failed at ngl=$tn : $_" -ForegroundColor Red
                    Start-Sleep -Seconds 3
                }
            }
            if (-not $ok) { throw "All ngl attempts failed for $Prefix $q" }
        }
        facet compare $baseOut $tf --label-a $BaseLabel --label-b $q --out (Join-Path $OutDir "${Prefix}_v2_${BaseLabel}_vs_${q}.md")
        facet xray $baseOut $tf --label-a $BaseLabel --label-b $q --title "facet GGUF X-ray — $Prefix ($BaseLabel vs $q)" --out (Join-Path $OutDir "${Prefix}_v2_${BaseLabel}_vs_${q}.html")
        $recArgs += "${q}=${tf},${free}"
    }
    if ($recArgs.Count -gt 0) {
        $cmdArgs = @("recovery", "--baseline", $baseOut, "--prompts", $Prompts, "--title", "facet v0.80 GGUF Recovery — $ModelLabel")
        foreach ($ra in $recArgs) { $cmdArgs += @("--run", $ra) }
        $cmdArgs += @("--out", (Join-Path $OutDir "${Prefix}_recovery.md"))
        facet @cmdArgs
    }
}

# --- 1. EXAONE-3.5-7.8B-Instruct-GGUF ---
Run-GgufSuite -Prefix "exaone-7-8b-gguf" -ModelLabel "LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct-GGUF" `
    -BaseLabel "bf16" -BaseFile "EXAONE-3.5-7.8B-Instruct-BF16.gguf" -BaseNgl 16 `
    -Quants @(
        @("q8_0", "EXAONE-3.5-7.8B-Instruct-Q8_0.gguf", 99),
        @("q4_k_m", "EXAONE-3.5-7.8B-Instruct-Q4_K_M.gguf", 99),
        @("iq4_xs", "EXAONE-3.5-7.8B-Instruct-IQ4_XS.gguf", 99)
    )

# --- 2. Qwen2.5-7B-Instruct-GGUF ---
Run-GgufSuite -Prefix "qwen-7b-gguf" -ModelLabel "Qwen/Qwen2.5-7B-Instruct-GGUF" `
    -BaseLabel "fp16" -BaseFile "qwen2.5-7b-instruct-fp16-00001-of-00004.gguf" -BaseNgl 16 `
    -Quants @(
        @("q8_0", "Qwen2.5-7B-Instruct-Q8_0.gguf", 99),
        @("q4_k_m", "Qwen2.5-7B-Instruct-Q4_K_M.gguf", 99),
        @("iq4_xs", "Qwen2.5-7B-Instruct-IQ4_XS.gguf", 99)
    )

Write-Host "==> ALL 7B/7.8B GGUF v0.80 BENCHMARKS COMPLETE" -ForegroundColor Green
