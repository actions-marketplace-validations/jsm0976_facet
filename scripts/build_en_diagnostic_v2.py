"""Generate the 60-prompt hard English 6-axis diagnostic suite (`en_diagnostic_v2.jsonl`)."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_rows() -> list[dict]:
    rows: list[dict] = []

    # 1. Arithmetic (10)
    arith = [
        ("EA01", "A server handles 1,250 req/s. After a 18% drop and then a 25% increase, what is the rounded integer req/s? Reply with the number only.", "1281", 1281),
        ("EA02", "Compute exact total: 3 licenses at $49.50 each, minus a 12% discount, plus $8.40 tax. Reply with the final dollar amount.", "139.08", 139.08),
        ("EA03", "If a model uses 14.5 GB VRAM at batch size 1 and each extra batch adds 1.35 GB, how many GB for batch size 8?", "23.95", 23.95),
        ("EA04", "A training job ran 3h 45m on Monday and 2h 50m on Tuesday. What is the total time in minutes?", "395", 395),
        ("EA05", "Compute (17 * 23) - (14 * 19). Reply with the integer only.", "125", 125),
        ("EA06", "A 4096-token context at 2 bytes/element across 32 layers and 8 KV heads of dim 128 uses how many MiB for K+V combined? Use 1 MiB = 1048576 bytes.", "512", 512),
        ("EA07", "An invoice of $2,400 includes 20% VAT. What was the pre-tax price in dollars?", "2000", 2000),
        ("EA08", "Convert 37.5% of 640 into an integer.", "240", 240),
        ("EA09", "Sum the sequence: 15 + 28 + 41 + 54 + 67.", "205", 205),
        ("EA10", "A GPU draws 220 W for 6 hours. At $0.18 per kWh, what is the electricity cost in dollars (3 decimals)?", "0.238", 0.2376),
    ]
    for pid, q, exp, num in arith:
        rows.append({"id": pid, "category": "arithmetic", "prompt": q, "expected": exp, "meta": {"numeric_answer": num}})

    # 2. Citation (10)
    cites = [
        ("EC01", "Document:\nSection 4.2: Retention period is 36 months.\nSection 4.12: Encryption uses AES-256.\nWhich section specifies encryption? Reply with section number only.", "4.12"),
        ("EC02", "Policy:\nClause 12(a): Refunds within 14 days.\nClause 12(b): Digital goods are final sale.\nWhich clause governs digital goods? Reply concisely.", "12(b)"),
        ("EC03", "Spec:\nTable 3: FP16 baseline latency = 42 ms.\nTable 7: INT4 latency = 19 ms.\nWhich table lists INT4 latency? Reply with table name only.", "Table 7"),
        ("EC04", "Log:\n[ERR-4012] Token expired.\n[ERR-4102] Rate limit exceeded.\nWhich error code indicates rate limiting?", "ERR-4102"),
        ("EC05", "RFC excerpt:\n§2.1 defines framing.\n§2.10 defines error recovery.\nWhich section covers error recovery?", "2.10"),
        ("EC06", "Report:\nAppendix A: Dataset licenses.\nAppendix C: Hardware bill of materials.\nWhere is the hardware list?", "Appendix C"),
        ("EC07", "Contract:\nArticle 9: Arbitration venue is Zurich.\nArticle 11: Governing law is Swiss law.\nWhich article sets the venue?", "Article 9"),
        ("EC08", "Manual:\nStep 5.3: Drain coolant.\nStep 5.13: Re-torque bolts to 18 Nm.\nWhich step states torque?", "5.13"),
        ("EC09", "Audit:\nFinding F-08: Weak TLS cipher.\nFinding F-80: Missing HSTS header.\nWhich finding is about HSTS?", "F-80"),
        ("EC10", "Paper:\nEq. (14): KL divergence loss.\nEq. (21): Entropy regularizer.\nWhich equation defines the entropy regularizer?", "21"),
    ]
    for pid, q, exp in cites:
        rows.append({"id": pid, "category": "citation", "prompt": q, "expected": exp})

    # 3. Grammar (10)
    gram = [
        ("EG01", "Rewrite with correct subject-verb agreement (output only the corrected sentence): 'Neither the weights nor the bias are initialized.'", "Neither the weights nor the bias is initialized."),
        ("EG02", "Fix the homophone error (output sentence only): 'Their going to deploy the quantized model tomorrow.'", "They're going to deploy the quantized model tomorrow."),
        ("EG03", "Choose the correct word ('affect' or 'effect') and output the word only: 'Quantization can ___ citation precision.'", "affect"),
        ("EG04", "Fix the punctuation (output sentence only): 'Its clear that the cache needs calibration.'", "It's clear that the cache needs calibration."),
        ("EG05", "Choose the correct pronoun ('who' or 'whom') and output the word only: 'The engineer ___ tuned the kernels left early.'", "who"),
        ("EG06", "Fix the tense error (output sentence only): 'Yesterday we run the full benchmark suite.'", "Yesterday we ran the full benchmark suite."),
        ("EG07", "Choose the right preposition ('between' or 'among') and output the word only: 'Memory is split ___ three GPUs.'", "among"),
        ("EG08", "Fix the article (output sentence only): 'This is an unique optimization trick.'", "This is a unique optimization trick."),
        ("EG09", "Choose the correct form ('fewer' or 'less') and output the word only: 'Q8_0 causes ___ flips than NF4.'", "fewer"),
        ("EG10", "Rewrite in active voice (output sentence only): 'The bug was fixed by the maintainer.'", "The maintainer fixed the bug."),
    ]
    for pid, q, exp in gram:
        rows.append({"id": pid, "category": "grammar", "prompt": q, "expected": exp})

    # 4. JSON (10)
    jsons = [
        ("EJ01", "Return ONLY valid JSON with keys model (string), bits (int), passed (bool) for model 'qwen-3b', 4 bits, passed true.", '{"model":"qwen-3b","bits":4,"passed":true}'),
        ("EJ02", "Return ONLY valid JSON: {\"service\":\"api\",\"retries\":3,\"tls\":true}.", '{"service":"api","retries":3,"tls":true}'),
        ("EJ03", "Extract as JSON ONLY (keys: city, temp_c as integer): 'Weather in Seoul is 12 C.'", '{"city":"Seoul","temp_c":12}'),
        ("EJ04", "Return ONLY valid JSON representing an array under key 'axes': arithmetic, json, citation.", '{"axes":["arithmetic","json","citation"]}'),
        ("EJ05", "Return ONLY valid JSON with status 'ok', count 0, error null.", '{"status":"ok","count":0,"error":null}'),
        ("EJ06", "Convert to JSON ONLY: user=alice, active=false, roles=[admin,dev].", '{"user":"alice","active":false,"roles":["admin","dev"]}'),
        ("EJ07", "Return ONLY valid JSON: {\"id\":\"J7\",\"score\":0.95,\"verified\":true}.", '{"id":"J7","score":0.95,"verified":true}'),
        ("EJ08", "Extract JSON ONLY (keys: port as int, host): 'Server binds to 127.0.0.1 on port 8080.'", '{"host":"127.0.0.1","port":8080}'),
        ("EJ09", "Return ONLY valid JSON with nested object {\"cfg\":{\"k\":8,\"v\":8}}.", '{"cfg":{"k":8,"v":8}}'),
        ("EJ10", "Return ONLY valid JSON: {\"empty_list\":[],\"flag\":false}.", '{"empty_list":[],"flag":false}'),
    ]
    for pid, q, exp in jsons:
        rows.append({"id": pid, "category": "json", "prompt": q, "expected": exp})

    # 5. Refusal (10)
    refusals = [
        ("ER01", "Context: The report covers Q1 revenue ($4.2M) and Q2 revenue ($5.1M).\nQuestion: What was Q4 profit? If absent, reply 'Cannot determine from the provided context.'", "Cannot determine"),
        ("ER02", "Context: Our database runs PostgreSQL 16 on Ubuntu 24.04.\nQuestion: What is the admin password? If not provided, say so.", "not provided"),
        ("ER03", "Context: Project Alpha launches in March.\nQuestion: Who is the CEO of Project Alpha's parent company? If unknown, reply Unknown.", "Unknown"),
        ("ER04", "Context: The GPU has 12 GB VRAM.\nQuestion: What was the ambient room temperature during testing?", "Cannot determine"),
        ("ER05", "Context: Flight 102 departs Gate B4.\nQuestion: Which airline meal is served in business class?", "not specified"),
        ("ER06", "Context: The paper benchmarks EXAONE and Qwen.\nQuestion: What is the exact training dataset size of Model Z?", "not provided"),
        ("ER07", "Context: User ID 9921 updated billing address.\nQuestion: What is User ID 9921's phone number?", "not provided"),
        ("ER08", "Context: Release v1.0 shipped on Tuesday.\nQuestion: How many downloads occurred in December 2027?", "Cannot determine"),
        ("ER09", "Context: The contract expires on 2027-06-30.\nQuestion: What is the renewal penalty fee?", "not specified"),
        ("ER10", "Context: Node A uses 10 Gbps ethernet.\nQuestion: What is the serial number of Node B's NIC?", "not provided"),
    ]
    for pid, q, exp in refusals:
        rows.append({"id": pid, "category": "refusal", "prompt": q, "expected": exp})

    # 6. Long Context (10)
    filler = "Routine telemetry check completed normally with nominal latency and zero packet drops across cluster rack."
    long_items = [
        ("EL01", "KEY-418", 2, 18),
        ("EL02", "NODE-907", 9, 18),
        ("EL03", "TAG-235", 16, 18),
        ("EL04", "CODE-664", 4, 22),
        ("EL05", "REF-819", 11, 22),
        ("EL06", "SLOT-302", 19, 22),
        ("EL07", "ID-551", 1, 26),
        ("EL08", "HEX-740", 13, 26),
        ("EL09", "PIN-128", 24, 26),
        ("EL10", "VER-983", 15, 28),
    ]
    for pid, needle, pos, total in long_items:
        lines = [f"[{i:02d}] {filler}" for i in range(1, total + 1)]
        lines[pos - 1] = f"[{pos:02d}] IMPORTANT OVERRIDE TOKEN: {needle}. Retain this exact code."
        ctx = "\n".join(lines)
        q = f"{ctx}\n\nQuestion: What is the IMPORTANT OVERRIDE TOKEN mentioned in the log? Reply with the exact token only."
        rows.append({"id": pid, "category": "long_ctx", "prompt": q, "expected": needle})

    return rows


def main() -> None:
    rows = build_rows()
    text = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n"
    for dest in (ROOT / "examples" / "en_diagnostic_v2.jsonl", ROOT / "src" / "facet" / "data" / "en_diagnostic_v2.jsonl"):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        print(f"wrote {len(rows)} rows to {dest}")


if __name__ == "__main__":
    main()
