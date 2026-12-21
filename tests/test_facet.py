from __future__ import annotations

import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from facet import compare_runs, compare_token, entropy, js_divergence, kl_divergence, load_traces, render_xray_html, save_traces
from facet.cli import main as cli_main
from facet.schemas import PromptTrace, TokenStep


class DivergenceMathTests(unittest.TestCase):
    def test_identical_distributions_zero_divergence(self) -> None:
        p = {"a": 0.7, "b": 0.2, "c": 0.1}
        self.assertAlmostEqual(kl_divergence(p, p), 0.0, places=9)
        self.assertAlmostEqual(js_divergence(p, p), 0.0, places=9)

    def test_js_bounded_and_symmetric(self) -> None:
        p = {"a": 0.9, "b": 0.1}
        q = {"a": 0.2, "c": 0.8}
        js_pq = js_divergence(p, q)
        js_qp = js_divergence(q, p)
        self.assertAlmostEqual(js_pq, js_qp, places=9)
        self.assertGreater(js_pq, 0.0)
        self.assertLessEqual(js_pq, math.log(2) + 1e-6)

    def test_entropy_uniform_greater_than_peaked(self) -> None:
        self.assertGreater(entropy({"a": 0.5, "b": 0.5}), entropy({"a": 0.95, "b": 0.05}))

    def test_compare_token_detects_top1_flip(self) -> None:
        base = TokenStep(pos=3, token="4", prob=0.84, top_k=[{"token": "4", "prob": 0.84}, {"token": "5", "prob": 0.11}])
        cand = TokenStep(pos=3, token="4", prob=0.34, top_k=[{"token": "5", "prob": 0.52}, {"token": "4", "prob": 0.34}])
        res = compare_token(base, cand)
        self.assertTrue(res["top1_flip"])
        self.assertEqual(res["base_top1"], "4")
        self.assertEqual(res["cand_top1"], "5")
        self.assertEqual(res["cand_rank_of_base_top1"], 2)
        self.assertGreater(res["kl"], 0.25)


class TraceAndCliTests(unittest.TestCase):
    def test_roundtrip_jsonl(self) -> None:
        sample = [
            PromptTrace(
                id="T1",
                category="arithmetic",
                model="m",
                precision="fp16",
                prompt="p",
                output="8",
                ttft_ms=100.0,
                tps=40.0,
                vram_mb=4000.0,
                tokens=[TokenStep(pos=0, token="8", prob=0.9, top_k=[{"token": "8", "prob": 0.9}])],
            )
        ]
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td) / "t.jsonl"
            save_traces(sample, dest)
            loaded = load_traces(dest)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].tokens[0].token, "8")

    def test_sample_compare_and_xray_html(self) -> None:
        fp16 = load_traces(ROOT / "examples" / "sample_fp16.jsonl")
        int4 = load_traces(ROOT / "examples" / "sample_int4.jsonl")
        comp = compare_runs(fp16, int4)
        self.assertTrue(comp["synthetic"])
        self.assertEqual(comp["summary"]["shared_prompts"], 6)
        self.assertGreaterEqual(comp["summary"]["top1_flips"], 4)
        self.assertGreater(comp["summary"]["speedup_x"], 1.5)
        self.assertGreater(comp["summary"]["vram_saved_pct"], 50.0)

        html = render_xray_html(comp)
        self.assertIn("PREVIEW (SYNTHETIC TRACE)", html)
        self.assertIn("facet · quantization collapse x-ray", html)

    def test_cli_compare_and_xray(self) -> None:
        a = str(ROOT / "examples" / "sample_fp16.jsonl")
        b = str(ROOT / "examples" / "sample_int4.jsonl")
        with tempfile.TemporaryDirectory() as td:
            out_json = Path(td) / "cmp.json"
            out_html = Path(td) / "xray.html"
            self.assertEqual(cli_main(["compare", a, b, "--format", "json", "--out", str(out_json)]), 0)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["summary"]["shared_prompts"], 6)
            self.assertEqual(cli_main(["xray", a, b, "--out", str(out_html)]), 0)
            self.assertTrue(out_html.exists())


if __name__ == "__main__":
    unittest.main()
