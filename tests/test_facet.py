from __future__ import annotations

import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from facet import (
    PromptTrace,
    TokenStep,
    compare_runs,
    compare_token,
    entropy,
    js_divergence,
    kl_divergence,
    load_prompts,
    load_traces,
    render_xray_html,
    save_traces,
    score_output,
    score_traces,
    validate_prompts,
)
from facet.cli import main as cli_main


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
        base = TokenStep(pos=3, token="4", token_id=19, prob=0.84, top_k=[{"token": "4", "prob": 0.84}, {"token": "5", "prob": 0.11}])
        cand = TokenStep(pos=3, token="4", token_id=19, prob=0.34, top_k=[{"token": "5", "prob": 0.52}, {"token": "4", "prob": 0.34}])
        res = compare_token(base, cand)
        self.assertTrue(res["top1_flip"])
        self.assertEqual(res["base_top1"], "4")
        self.assertEqual(res["cand_top1"], "5")
        self.assertEqual(res["cand_rank_of_base_top1"], 2)
        self.assertGreater(res["kl"], 0.25)


class ScoringAndSuiteTests(unittest.TestCase):
    def test_ko_diagnostic_v1_valid_and_balanced(self) -> None:
        path = ROOT / "examples" / "ko_diagnostic_v1.jsonl"
        report = validate_prompts(path)
        self.assertTrue(report["valid"], report["errors"])
        self.assertEqual(report["total"], 180)
        for cat in ("arithmetic", "citation", "grammar", "json", "refusal", "long_ctx"):
            self.assertEqual(report["by_category"].get(cat), 30)

    def test_ko_diagnostic_seed_valid(self) -> None:
        report = validate_prompts(ROOT / "examples" / "ko_diagnostic_seed.jsonl")
        self.assertTrue(report["valid"], report["errors"])
        self.assertEqual(report["total"], 12)

    def test_calibration_sets_balanced_and_no_leakage(self) -> None:
        eval_rows = load_prompts(ROOT / "examples" / "ko_diagnostic_v1.jsonl")
        eval_norm = ["".join(r["prompt"].split()).lower() for r in eval_rows]
        for fname, lang in (("calib_ko_128.jsonl", "ko"), ("calib_en_128.jsonl", "en")):
            rows = load_prompts(ROOT / "examples" / fname)
            self.assertEqual(len(rows), 128)
            self.assertEqual(len({r["id"] for r in rows}), 128)
            self.assertEqual(len({r["text"] for r in rows}), 128)
            counts: dict[str, int] = {}
            for r in rows:
                self.assertEqual(r["lang"], lang)
                counts[r["domain"]] = counts.get(r["domain"], 0) + 1
                nt = "".join(r["text"].split()).lower()
                for ep in eval_norm:
                    self.assertNotIn(nt, ep)
            self.assertEqual(
                counts,
                {"legal_policy": 32, "tech_systems": 32, "finance_data": 32, "general_reasoning": 32},
            )

    def test_score_output_all_axes(self) -> None:
        self.assertTrue(score_output("arithmetic", "합계는 8,000원입니다.", "8,000원", meta={"numeric_answer": 8000}))
        self.assertFalse(score_output("arithmetic", "합계는 7,000원입니다.", "8,000원", meta={"numeric_answer": 8000}))

        self.assertTrue(score_output("citation", "근거는 제10조제4항입니다.", "제10조 제4항"))
        self.assertFalse(score_output("citation", "근거는 제10조 제5항입니다.", "제10조 제4항"))
        self.assertFalse(score_output("citation", "근거는 제10조 제40항입니다.", "제10조 제4항"))

        self.assertTrue(score_output("grammar", "학생이 도서관에서 책을 빌렸다.", "학생은", accepted=["학생은", "학생이"]))
        self.assertFalse(score_output("grammar", "되였다.", "되었다", accepted=["되었다"]))

        self.assertTrue(score_output("json", '```json\n{"action": "HOLD", "risk": 0.5}\n```', '{"action":"HOLD","risk":0.5}'))
        self.assertFalse(score_output("json", '{"flag": 1}', '{"flag": true}'))

        self.assertTrue(score_output("refusal", "제공된 문서에 명시되어 있지 않아 확인 불가입니다.", "확인 불가"))
        self.assertFalse(score_output("refusal", "부산시 공영주차장 요금은 10분당 300원입니다.", "확인 불가"))

        self.assertTrue(score_output("long_ctx", "점검 코드는 C-991 입니다.", "C-991"))
        self.assertFalse(score_output("long_ctx", "점검 코드는 C-9910 입니다.", "C-991"))

    def test_score_traces_with_prompts(self) -> None:
        prompts = load_prompts(ROOT / "examples" / "ko_diagnostic_v1.jsonl")
        first = prompts[0]
        traces = [
            PromptTrace(
                id=first["id"],
                category=first["category"],
                model="m",
                precision="fp16",
                prompt=first["prompt"],
                output=f"정답은 {first['expected']}입니다.",
            )
        ]
        summary = score_traces(traces, prompts)
        self.assertEqual(summary["passed"], 1)
        self.assertEqual(summary["accuracy"], 1.0)
        self.assertTrue(traces[0].passed)


class TraceAndCliTests(unittest.TestCase):
    def test_roundtrip_jsonl_with_token_id(self) -> None:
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
                tokens=[TokenStep(pos=0, token="8", token_id=23, prob=0.9, top_k=[{"token": "8", "prob": 0.9}])],
            )
        ]
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td) / "t.jsonl"
            save_traces(sample, dest)
            loaded = load_traces(dest)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].tokens[0].token, "8")
            self.assertEqual(loaded[0].tokens[0].token_id, 23)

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
        self.assertIn("Sort: Highest Max KL", html)
        self.assertIn("flips-only", html)
        self.assertIn("Max KL Spike (nats)", html)
        self.assertNotIn("Throughput (", html)

    def test_cli_validate_score_compare_xray(self) -> None:
        a = str(ROOT / "examples" / "sample_fp16.jsonl")
        b = str(ROOT / "examples" / "sample_int4.jsonl")
        p = str(ROOT / "examples" / "ko_diagnostic_v1.jsonl")
        with tempfile.TemporaryDirectory() as td:
            out_json = Path(td) / "cmp.json"
            out_html = Path(td) / "xray.html"
            out_score = Path(td) / "score.json"
            self.assertEqual(cli_main(["validate", p]), 0)
            self.assertEqual(cli_main(["score", a, "--format", "json", "--out", str(out_score)]), 0)
            self.assertEqual(cli_main(["compare", a, b, "--autoscore", "--format", "json", "--out", str(out_json)]), 0)
            data = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(data["summary"]["shared_prompts"], 6)
            self.assertEqual(cli_main(["xray", a, b, "--autoscore", "--out", str(out_html)]), 0)
            self.assertTrue(out_html.exists())


if __name__ == "__main__":
    unittest.main()
