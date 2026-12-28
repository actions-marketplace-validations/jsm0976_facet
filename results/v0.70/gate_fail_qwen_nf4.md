# facet CI Regression Gate

- **Verdict:** **❌ FAIL** (0/3 checks passed)
- **Comparison:** `fp16` → `nf4` (`Qwen/Qwen2.5-3B-Instruct`)

| Metric | Actual | Limit | Status |
| --- | ---: | ---: | :---: |
| `mean_kl` | 0.3559 | <= 0.1500 | ❌ FAIL |
| `top1_flip_rate` | 11.11% (0.1111) | <= 5.00% (0.0500) | ❌ FAIL |
| `axis_kl:citation` | 0.2915 | <= 0.2000 | ❌ FAIL |
