# facet CI Regression Gate

- **Verdict:** **✅ PASS** (3/3 checks passed)
- **Comparison:** `bf16` → `q8_0` (`LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct-GGUF`)

| Metric | Actual | Limit | Status |
| --- | ---: | ---: | :---: |
| `mean_kl` | 0.0040 | <= 0.0500 | ✅ PASS |
| `top1_flip_rate` | 0.74% (0.0074) | <= 2.00% (0.0200) | ✅ PASS |
| `axis_kl:citation` | 0.0037 | <= 0.0500 | ✅ PASS |
