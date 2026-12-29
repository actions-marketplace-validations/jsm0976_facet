# facet v0.9.0 Sample Audit

- **Overall Verdict:** **✅ PASS**
- **Candidates Audited:** 1
- **Output Directory:** `results\v0.90\sample_audit`

| Candidate | Mean KL | p95 KL | Max KL | Top-1 Flip | Severity | Gate | Top Recommendation | Artifacts |
| --- | ---: | ---: | ---: | ---: | :---: | :---: | --- | --- |
| `int4` | 0.1053 | 0.7378 | 0.91 | 12.90% | `DEGRADED` | ✅ PASS | Apply projection-level mixed precision (`--keep-fp16`) | [xray](int4_xray.html) · [diag](int4_diagnose.md) · [gate](int4_gate.md) |

## Unified Artifacts

- [Matrix Dashboard (HTML)](matrix.html)
- [Matrix Summary (Markdown)](matrix.md)
- [Audit JSON](audit_summary.json)
