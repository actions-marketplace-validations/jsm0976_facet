$ErrorActionPreference = "Stop"
$env:PATH = "C:\Users\Administrator\facet\.venv\Scripts;" + $env:PATH
$env:USE_HUB_KERNELS = "NO"
$env:PYTHONUNBUFFERED = "1"
Set-Location C:\Users\Administrator\facet

$OutDir = "runs\v1.30"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

# 1. Build a balanced 12-prompt subset of ko_v2 (2 per category) for fast multi-family Logit-Lens.
$SubsetScript = "C:\Users\Administrator\.gemini\antigravity\brain\58a907ec-1165-4ce7-8e71-a51bc0636dab\scratch\make_ko12.py"
@"
import json
from collections import defaultdict
from pathlib import Path
from facet.suites import resolve_suite_path

src = resolve_suite_path("ko_v2")
buckets = defaultdict(list)
for line in src.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    row = json.loads(line)
    cat = row["category"]
    if len(buckets[cat]) < 2:
        buckets[cat].append(row)

out_rows = []
for cat in sorted(buckets):
    out_rows.extend(buckets[cat])

dest = Path("runs/v1.30/ko_v2_12q.jsonl")
dest.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out_rows) + "\n", encoding="utf-8")
print(f"wrote {dest} ({len(out_rows)} prompts)")
"@ | Set-Content -Path $SubsetScript -Encoding UTF8

python $SubsetScript
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 2. Qwen3-1.7B NF4 Logit-Lens (reuses existing v1.20 full ko_v2 traces!)
Write-Host "=== [1/4] Qwen3-1.7B NF4 Logit-Lens ==="
facet lens --model Qwen/Qwen3-1.7B `
  --baseline runs\v1.20\qwen3-1-7b_ko_v2_fp16.jsonl `
  --candidate runs\v1.20\qwen3-1-7b_ko_v2_nf4_tf.jsonl `
  --precision nf4 --top-flips 6 `
  --json-out "$OutDir\qwen3-1-7b_nf4_lens.json" `
  --md-out "$OutDir\qwen3-1-7b_nf4_lens.md" `
  --html-out "$OutDir\qwen3-1-7b_nf4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 3. Qwen2.5-3B-Instruct 12q FP16 + NF4 + KV_INT4 + Logit-Lens
Write-Host "=== [2/4] Qwen2.5-3B-Instruct 12q traces ==="
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\ko_v2_12q.jsonl" --precision fp16 --max-new-tokens 64 --out "$OutDir\qwen2-5-3b_fp16.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\ko_v2_12q.jsonl" --precision nf4 --teacher-forcing-from "$OutDir\qwen2-5-3b_fp16.jsonl" --out "$OutDir\qwen2-5-3b_nf4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model Qwen/Qwen2.5-3B-Instruct --prompts "$OutDir\ko_v2_12q.jsonl" --precision fp16 --kv-cache int4 --teacher-forcing-from "$OutDir\qwen2-5-3b_fp16.jsonl" --out "$OutDir\qwen2-5-3b_kv_int4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "=== [2b/4] Qwen2.5-3B-Instruct NF4 Logit-Lens ==="
facet lens --model Qwen/Qwen2.5-3B-Instruct `
  --baseline "$OutDir\qwen2-5-3b_fp16.jsonl" `
  --candidate "$OutDir\qwen2-5-3b_nf4_tf.jsonl" `
  --precision nf4 --top-flips 6 `
  --json-out "$OutDir\qwen2-5-3b_nf4_lens.json" `
  --md-out "$OutDir\qwen2-5-3b_nf4_lens.md" `
  --html-out "$OutDir\qwen2-5-3b_nf4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "=== [3/4] Qwen2.5-3B-Instruct KV_INT4 Logit-Lens ==="
facet lens --model Qwen/Qwen2.5-3B-Instruct `
  --baseline "$OutDir\qwen2-5-3b_fp16.jsonl" `
  --candidate "$OutDir\qwen2-5-3b_kv_int4_tf.jsonl" `
  --precision fp16 --kv-cache int4 --top-flips 6 `
  --json-out "$OutDir\qwen2-5-3b_kv_int4_lens.json" `
  --md-out "$OutDir\qwen2-5-3b_kv_int4_lens.md" `
  --html-out "$OutDir\qwen2-5-3b_kv_int4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# 4. EXAONE-3.5-2.4B-Instruct 12q FP16 + NF4 + Logit-Lens
Write-Host "=== [4/4] EXAONE-3.5-2.4B-Instruct 12q traces + NF4 Logit-Lens ==="
facet run-hf --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct --prompts "$OutDir\ko_v2_12q.jsonl" --precision fp16 --max-new-tokens 64 --out "$OutDir\exaone-2-4b_fp16.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet run-hf --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct --prompts "$OutDir\ko_v2_12q.jsonl" --precision nf4 --teacher-forcing-from "$OutDir\exaone-2-4b_fp16.jsonl" --out "$OutDir\exaone-2-4b_nf4_tf.jsonl"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
facet lens --model LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct `
  --baseline "$OutDir\exaone-2-4b_fp16.jsonl" `
  --candidate "$OutDir\exaone-2-4b_nf4_tf.jsonl" `
  --precision nf4 --top-flips 6 `
  --json-out "$OutDir\exaone-2-4b_nf4_lens.json" `
  --md-out "$OutDir\exaone-2-4b_nf4_lens.md" `
  --html-out "$OutDir\exaone-2-4b_nf4_lens.html"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "=== ALL v1.3.0 LOGIT-LENS RUNS COMPLETE ==="
