$ErrorActionPreference = "Stop"
$env:PATH = "C:\Users\Administrator\facet\.venv\Scripts;" + $env:PATH
$env:USE_HUB_KERNELS = "NO"
$env:PYTHONUNBUFFERED = "1"
Set-Location C:\Users\Administrator\facet

$OutDir = "runs\v2.01"
$ResDir = "results\v2.01"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
New-Item -ItemType Directory -Force -Path $ResDir | Out-Null

# 1. Build tiny balanced 4-prompt preset subset (arithmetic, citation, grammar, json) + 3-prompt Qwen3 <think> subset
$SubsetScript = "C:\Users\Administrator\.gemini\antigravity\brain\58a907ec-1165-4ce7-8e71-a51bc0636dab\scratch\make_v201_subsets.py"
@"
import json
from pathlib import Path
from facet.suites import resolve_suite_path

src = resolve_suite_path("ko_v2")
by_id = {}
for line in src.read_text(encoding="utf-8").splitlines():
    if line.strip():
        r = json.loads(line)
        by_id[r["id"]] = r

p4_ids = ["HA02", "HC01", "HG01", "HJ01"]
p4 = [by_id[i] for i in p4_ids if i in by_id]
Path("runs/v2.01/preset_4q.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in p4) + "\n", encoding="utf-8")

q3_ids = ["HJ01", "HR01", "HC01"]
q3 = [by_id[i] for i in q3_ids if i in by_id]
Path("runs/v2.01/qwen3_3q.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in q3) + "\n", encoding="utf-8")
print(f"wrote preset_4q ({len(p4)}) and qwen3_3q ({len(q3)})")
"@ | Set-Content -Path $SubsetScript -Encoding UTF8

python $SubsetScript
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 2. Qwen2.5-3B-Instruct 4q: FP16, KV_INT4 TF, NF4 TF + clean token_id Logit-Lens (NF4)
Write-Host "=== [1/3] Qwen2.5-3B-Instruct 4q traces + clean NF4 Logit-Lens ==="
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\preset_4q.jsonl" --precision fp16 --max-new-tokens 48 --out "$OutDir\qwen2-5-3b_fp16.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\preset_4q.jsonl" --precision fp16 --kv-cache int4 --teacher-forcing-from "$OutDir\qwen2-5-3b_fp16.jsonl" --out "$OutDir\qwen2-5-3b_kv_int4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\preset_4q.jsonl" --precision nf4 --teacher-forcing-from "$OutDir\qwen2-5-3b_fp16.jsonl" --out "$OutDir\qwen2-5-3b_nf4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet lens --model Qwen/Qwen2.5-3B-Instruct `
  --baseline "$OutDir\qwen2-5-3b_fp16.jsonl" `
  --candidate "$OutDir\qwen2-5-3b_nf4_tf.jsonl" `
  --precision nf4 --top-flips 6 `
  --json-out "$OutDir\qwen2-5-3b_nf4_lens.json" `
  --md-out "$OutDir\qwen2-5-3b_nf4_lens.md" `
  --html-out "$OutDir\qwen2-5-3b_nf4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 3. Qwen3-1.7B 3q: FP16, NF4 TF + clean token_id Logit-Lens (NF4)
Write-Host "=== [2/3] Qwen3-1.7B 3q <think> traces + clean NF4 Logit-Lens ==="
facet run-hf --model Qwen/Qwen3-1.7B --prompts "$OutDir\qwen3_3q.jsonl" --precision fp16 --max-new-tokens 160 --out "$OutDir\qwen3-1-7b_fp16.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model Qwen/Qwen3-1.7B --prompts "$OutDir\qwen3_3q.jsonl" --precision nf4 --teacher-forcing-from "$OutDir\qwen3-1-7b_fp16.jsonl" --out "$OutDir\qwen3-1-7b_nf4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet lens --model Qwen/Qwen3-1.7B `
  --baseline "$OutDir\qwen3-1-7b_fp16.jsonl" `
  --candidate "$OutDir\qwen3-1-7b_nf4_tf.jsonl" `
  --precision nf4 --top-flips 6 `
  --json-out "$OutDir\qwen3-1-7b_nf4_lens.json" `
  --md-out "$OutDir\qwen3-1-7b_nf4_lens.md" `
  --html-out "$OutDir\qwen3-1-7b_nf4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 4. EXAONE-3.5-2.4B-Instruct 4q (native): FP16, NF4 TF
Write-Host "=== [3/3] EXAONE-3.5-2.4B-Instruct 4q traces (native) ==="
facet run-hf --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct --prompts "$OutDir\preset_4q.jsonl" --precision fp16 --max-new-tokens 48 --out "$OutDir\exaone-2-4b_fp16.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct --prompts "$OutDir\preset_4q.jsonl" --precision nf4 --teacher-forcing-from "$OutDir\exaone-2-4b_fp16.jsonl" --out "$OutDir\exaone-2-4b_nf4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 5. Build upgraded multi-preset facet-playground.html & copy clean lens reports to results/v2.01
Copy-Item "$OutDir\qwen2-5-3b_nf4_lens.*", "$OutDir\qwen3-1-7b_nf4_lens.*" -Destination $ResDir -Force

facet playground `
  --preset "Qwen2.5-3B · KV-Cache INT4 Collapse (Real GPU)=$OutDir\qwen2-5-3b_fp16.jsonl,$OutDir\qwen2-5-3b_kv_int4_tf.jsonl,results\v1.30\qwen2-5-3b_kv_int4_lens.json" `
  --preset "Qwen3-1.7B · NF4 <think> CoT (Real GPU)=$OutDir\qwen3-1-7b_fp16.jsonl,$OutDir\qwen3-1-7b_nf4_tf.jsonl,$OutDir\qwen3-1-7b_nf4_lens.json" `
  --preset "EXAONE-3.5-2.4B · NF4 + Late Logit-Lens (Real GPU)=$OutDir\exaone-2-4b_fp16.jsonl,$OutDir\exaone-2-4b_nf4_tf.jsonl,results\v1.30\exaone-2-4b_nf4_lens.json" `
  --preset "Synthetic Sample (Bundled 6q)=sample_fp16,sample_int4" `
  --out "$ResDir\facet-playground.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "=== v2.0.1 PRESETS & CLEAN LOGIT-LENS DONE ==="
Get-ChildItem $ResDir | Select-Object Name, Length | Format-Table -AutoSize
