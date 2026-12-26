# facet 데스크탑 원클릭 실행 스크립트 (Windows / RTX 4070 SUPER)
# GitHub: https://github.com/jsm0976/facet

$ErrorActionPreference = "Stop"

# 1. Python 확인
$pyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pyCmd) {
    $pyCmd = Get-Command py -ErrorAction SilentlyContinue
}
if (-not $pyCmd) {
    throw "Python을 찾을 수 없습니다. https://www.python.org/downloads/ 에서 Python 3.11 또는 3.12를 설치해 주세요."
}
$PY = $pyCmd.Source
Write-Host "==> Python: $PY" -ForegroundColor Cyan

# 2. repo clone 또는 pull
if (Test-Path "facet\.git") {
    Write-Host "==> 기존 facet 폴더 업데이트 중 (git pull)..." -ForegroundColor Cyan
    Set-Location facet
    git pull origin main
} elseif ((Test-Path ".git") -and (Test-Path "scripts\run_desktop_suite.ps1")) {
    Write-Host "==> 현재 facet 폴더에서 업데이트 중 (git pull)..." -ForegroundColor Cyan
    git pull origin main
} else {
    Write-Host "==> jsm0976/facet 클론 중..." -ForegroundColor Cyan
    git clone https://github.com/jsm0976/facet.git
    if ($LASTEXITCODE -ne 0) { throw "git clone 실패 (git 설치 여부를 확인해 주세요)." }
    Set-Location facet
}

# 3. 가상환경 생성 & 활성화
if (-not (Test-Path ".venv\Scripts\Activate.ps1")) {
    Write-Host "==> 가상환경(.venv) 생성 중..." -ForegroundColor Cyan
    & $PY -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "venv 생성 실패" }
}
& .\.venv\Scripts\Activate.ps1

# 4. CUDA PyTorch + facet[gpu] 설치
Write-Host "==> Python 버전: $(python --version)" -ForegroundColor Cyan
Write-Host "==> pip 업그레이드 및 CUDA PyTorch 설치 중..." -ForegroundColor Cyan
python -m pip install --upgrade pip

$torchInstalled = $false
foreach ($cudaTag in @("cu128", "cu126", "cu124")) {
    Write-Host "==> torch ($cudaTag) 설치 시도 중..." -ForegroundColor Cyan
    python -m pip install torch --index-url "https://download.pytorch.org/whl/$cudaTag"
    if ($LASTEXITCODE -eq 0) {
        $torchInstalled = $true
        Write-Host "==> torch ($cudaTag) 설치 성공!" -ForegroundColor Green
        break
    }
    Write-Host "==> torch ($cudaTag) 실패, 다음 버전 시도..." -ForegroundColor Yellow
}
if (-not $torchInstalled) {
    throw "CUDA PyTorch 설치 실패 (cu128/cu126/cu124 모두 실패). Python 버전(3.11~3.13 권장)과 위 에러 메시지를 확인해 주세요."
}

Write-Host "==> facet[gpu] 설치 중..." -ForegroundColor Cyan
python -m pip install -e ".[gpu]"
if ($LASTEXITCODE -ne 0) { throw "facet[gpu] 설치 실패" }

# 5. GPU 확인
Write-Host "`n==> GPU 인식 확인:" -ForegroundColor Green
python -c "import torch; print('torch:', torch.__version__, '| cuda:', torch.cuda.is_available(), '| gpu:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NONE')"
if ($LASTEXITCODE -ne 0) { throw "CUDA 확인 실패" }

# 6. 12문항 스모크 테스트 실행
Set-ExecutionPolicy -Scope Process Bypass -Force
Write-Host "`n==> 1단계: 12문항 스모크 테스트 실행 (-Quick)..." -ForegroundColor Yellow
& .\scripts\run_desktop_suite.ps1 -Quick
if ($LASTEXITCODE -ne 0) { throw "스모크 테스트 실패" }

# 7. 본 실험 여부 확인
$ans = Read-Host "`n스모크 테스트 완료! 이어서 180문항 본 실험을 바로 돌릴까요? (y/N)"
if ($ans -match "^[yY]$") {
    Write-Host "==> 2단계: 180문항 본 실험 실행..." -ForegroundColor Green
    & .\scripts\run_desktop_suite.ps1
    Write-Host "`n==> 전체 완료! runs\ 폴더를 확인하세요." -ForegroundColor Cyan
} else {
    Write-Host "나중에 본 실험 돌릴 때: .\scripts\run_desktop_suite.ps1" -ForegroundColor Cyan
}
