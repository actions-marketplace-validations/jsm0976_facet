"""Standalone interactive HTML X-ray viewer for quantization collapse traces."""

from __future__ import annotations

import html
import json
from typing import Any


def render_xray_html(comparison: dict[str, Any], *, title: str | None = None) -> str:
    """Render a zero-dependency interactive HTML viewer inspecting FP16 vs quantized tokens."""
    labels = comparison["labels"]
    page_title = title or f"facet X-ray — {labels['base']} vs {labels['cand']}"
    payload_json = json.dumps(comparison, ensure_ascii=False).replace("</", "<\\/")
    synthetic_banner = (
        '<div class="syn-banner"><strong>PREVIEW (SYNTHETIC TRACE):</strong> '
        "This demo uses a small synthetic trace to preview the X-ray interface before "
        "uploading real RTX 4070 SUPER (EXAONE-3.5 / Qwen2.5) quantization runs.</div>"
        if comparison.get("synthetic")
        else ""
    )

    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(page_title)}</title>
<style>
  :root {{
    --bg: #faf9f6;
    --surface: #ffffff;
    --sub: #f2f0ec;
    --border: #e4e1db;
    --border-strong: #cbc6bc;
    --text: #181816;
    --text-sub: #4a4843;
    --muted: #76726a;
    --navy: #1d3557;
    --teal: #1e6b52;
    --amber: #b45309;
    --red: #a63434;
    --red-bg: #fceaea;
    --amber-bg: #fef3dc;
    --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    --sans: "Inter", "Noto Sans KR", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--text); font: 14.5px/1.6 var(--sans); }}
  .wrap {{ max-width: 1100px; margin: 0 auto; padding: 36px 24px 64px; }}
  .kicker {{ font: 600 11.5px/1 var(--mono); color: var(--navy); letter-spacing: .08em; text-transform: uppercase; }}
  h1 {{ margin: 8px 0 6px; font-size: 26px; letter-spacing: -.025em; }}
  .sub {{ margin: 0 0 18px; color: var(--muted); font-size: 13.5px; }}
  .syn-banner {{
    margin: 0 0 20px; padding: 10px 14px; border: 1px solid #e7c98f;
    background: #fdf6e7; color: #7a4c08; border-radius: 6px; font-size: 13px;
  }}
  .kpis {{
    display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px;
    padding: 16px 0; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);
    margin-bottom: 24px;
  }}
  .kpi-val {{ font: 700 20px/1.2 var(--mono); color: var(--text); }}
  .kpi-lbl {{ font-size: 12px; color: var(--muted); margin-top: 3px; }}
  .cat-panel {{
    background: var(--surface); border: 1px solid var(--border); border-radius: 6px;
    padding: 16px 18px; margin-bottom: 24px;
  }}
  .cat-panel h2 {{ margin: 0 0 12px; font-size: 14px; font-weight: 700; color: var(--navy); }}
  .cat-row {{
    display: grid; grid-template-columns: 120px minmax(0, 1fr) 74px 86px;
    gap: 10px; align-items: center; margin: 7px 0; font-size: 12.5px;
  }}
  .track {{ height: 8px; background: var(--sub); border-radius: 2px; overflow: hidden; }}
  .fill {{ height: 100%; background: var(--navy); border-radius: 2px; }}
  .fill.hi {{ background: var(--red); }}
  .fill.md {{ background: var(--amber); }}
  .mono {{ font-family: var(--mono); }}
  .layout {{ display: grid; grid-template-columns: minmax(0, 1.35fr) minmax(300px, 0.95fr); gap: 18px; align-items: start; }}
  .card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 6px; padding: 16px 18px; }}
  .tabs {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 14px; }}
  .tab {{
    border: 1px solid var(--border); background: var(--bg); color: var(--text-sub);
    padding: 5px 10px; border-radius: 4px; font: 500 12px/1.2 var(--mono); cursor: pointer;
  }}
  .tab.active {{ background: var(--navy); color: #fff; border-color: var(--navy); }}
  .prompt-box {{
    padding: 10px 12px; background: var(--sub); border-radius: 4px;
    font-size: 13px; color: var(--text-sub); margin-bottom: 14px;
  }}
  .prompt-box strong {{ color: var(--text); }}
  .stream {{
    display: flex; flex-wrap: wrap; gap: 5px 4px; padding: 12px;
    border: 1px solid var(--border); border-radius: 4px; background: var(--bg);
    min-height: 84px; line-height: 1.9;
  }}
  .tok {{
    display: inline-flex; flex-direction: column; align-items: center;
    padding: 3px 7px; border-radius: 4px; border: 1px solid var(--border);
    background: #fff; cursor: pointer; font: 500 13.5px/1.25 var(--mono);
    transition: transform .08s ease, border-color .1s ease;
  }}
  .tok:hover {{ border-color: var(--navy); transform: translateY(-1px); }}
  .tok.selected {{ outline: 2px solid var(--navy); outline-offset: 1px; }}
  .tok.low {{ background: #eef4f1; border-color: #c7ddd3; }}
  .tok.mid {{ background: var(--amber-bg); border-color: #e6c684; }}
  .tok.high {{ background: var(--red-bg); border-color: #e0a6a6; color: var(--red); font-weight: 700; }}
  .tok small {{ font-size: 9.5px; color: var(--muted); font-weight: 400; margin-top: 1px; }}
  .tok.high small {{ color: var(--red); }}
  .legend {{ display: flex; flex-wrap: wrap; gap: 14px; font-size: 11.5px; color: var(--muted); margin-top: 10px; }}
  .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: middle; border: 1px solid rgba(0,0,0,.1); }}
  .inspector h3 {{ margin: 0 0 10px; font-size: 14.5px; display: flex; justify-content: space-between; align-items: center; }}
  .flip-badge {{ font: 700 11px/1 var(--mono); padding: 3px 7px; border-radius: 3px; background: var(--red-bg); color: var(--red); }}
  .ok-badge {{ font: 700 11px/1 var(--mono); padding: 3px 7px; border-radius: 3px; background: #e8f3ee; color: var(--teal); }}
  .stat-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 14px; }}
  .stat {{ background: var(--bg); border: 1px solid var(--border); border-radius: 4px; padding: 8px 9px; }}
  .stat .v {{ font: 700 14px/1.2 var(--mono); }}
  .stat .l {{ font-size: 11px; color: var(--muted); }}
  .dist-head {{ font: 600 11.5px/1.4 var(--mono); color: var(--navy); margin: 12px 0 6px; text-transform: uppercase; letter-spacing: .04em; }}
  .bar-row {{ display: grid; grid-template-columns: 92px minmax(0, 1fr) 52px; gap: 8px; align-items: center; margin: 5px 0; font: 500 12px/1.2 var(--mono); }}
  .bar-row .t {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .btrack {{ height: 9px; background: var(--sub); border-radius: 2px; overflow: hidden; }}
  .bfill {{ height: 100%; background: var(--navy); }}
  .bfill.cand {{ background: #b45309; }}
  .bfill.flip {{ background: var(--red); }}
  .footer-note {{ margin-top: 26px; font-size: 12px; color: var(--muted); border-top: 1px solid var(--border); padding-top: 12px; }}
  @media (max-width: 860px) {{
    .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    .layout {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<div class="wrap">
  <div class="kicker">facet · quantization collapse x-ray</div>
  <h1>{html.escape(page_title)}</h1>
  <p class="sub" id="subtitle"></p>
  {synthetic_banner}

  <div class="kpis" id="kpis"></div>

  <div class="cat-panel">
    <h2>Collapse by Korean Diagnostic Axis (mean KL divergence)</h2>
    <div id="cats"></div>
  </div>

  <div class="layout">
    <div class="card">
      <div class="tabs" id="tabs"></div>
      <div class="prompt-box" id="prompt-box"></div>
      <div class="stream" id="stream"></div>
      <div class="legend">
        <span><i class="dot" style="background:#eef4f1"></i>Stable (KL &lt; 0.10)</span>
        <span><i class="dot" style="background:#fef3dc"></i>Shift (0.10 ≤ KL &lt; 0.25)</span>
        <span><i class="dot" style="background:#fceaea"></i>Collapse / Top-1 Flip (KL ≥ 0.25 or flip)</span>
      </div>
    </div>

    <div class="card inspector" id="inspector">
      <h3>Click any token to inspect</h3>
      <p style="color:var(--muted);font-size:13px;">Select a token on the left to compare top-5 probability distributions.</p>
    </div>
  </div>

  <p class="footer-note">
    Generated by <code>facet</code> (pure Python stdlib, zero runtime dependencies) · <a href="https://github.com/jsm0976/facet" style="color:var(--navy)">github.com/jsm0976/facet</a>
  </p>
</div>

<script>
const DATA = {payload_json};
const s = DATA.summary;
const lb = DATA.labels;

document.getElementById("subtitle").textContent =
  `Model: ${{lb.model}} · Comparing ${{lb.base}} (baseline) vs ${{lb.cand}} (quantized) · ${{s.shared_prompts}} prompts / ${{s.total_tokens}} aligned tokens`;

const kpis = [
  [s.mean_kl.toFixed(3), "Mean KL (nats)"],
  [(s.top1_flip_rate * 100).toFixed(1) + "%", `Top-1 Flip (${{s.top1_flips}}/${{s.total_tokens}})`],
  [s.speedup_x ? s.speedup_x.toFixed(2) + "x" : "—", `Throughput (${{s.base_tps}} → ${{s.cand_tps}} tok/s)`],
  [s.vram_saved_pct !== null ? "-" + s.vram_saved_pct.toFixed(1) + "%" : "—", `VRAM (${{s.base_vram_mb}} → ${{s.cand_vram_mb}} MB)`],
  [s.base_ttft_ms && s.cand_ttft_ms ? `${{s.base_ttft_ms.toFixed(0)}}→${{s.cand_ttft_ms.toFixed(0)}}ms` : "—", "Mean TTFT"]
];
document.getElementById("kpis").innerHTML = kpis.map(
  ([v, l]) => `<div><div class="kpi-val">${{v}}</div><div class="kpi-lbl">${{l}}</div></div>`
).join("");

const maxCatKl = Math.max(0.01, ...DATA.by_category.map(c => c.mean_kl));
document.getElementById("cats").innerHTML = DATA.by_category.map(c => {{
  const pct = Math.max(3, (c.mean_kl / maxCatKl) * 100);
  const cls = c.mean_kl >= 0.25 ? "hi" : (c.mean_kl >= 0.10 ? "md" : "");
  return `<div class="cat-row">
    <span class="mono">${{c.category}}</span>
    <div class="track"><div class="fill ${{cls}}" style="width:${{pct.toFixed(1)}}%"></div></div>
    <span class="mono" style="text-align:right">KL ${{c.mean_kl.toFixed(3)}}</span>
    <span class="mono" style="text-align:right;color:var(--muted)">${{(c.flip_rate*100).toFixed(1)}}% flip</span>
  </div>`;
}}).join("");

let activeIdx = 0;
let activeTok = 0;

function esc(str) {{
  return String(str).replace(/[&<>"']/g, m => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[m]));
}}

function renderBars(rows, cls) {{
  return rows.map(r => {{
    const w = Math.max(1, Math.min(100, r.prob * 100));
    return `<div class="bar-row">
      <span class="t" title="${{esc(r.token)}}">${{esc(r.token)}}</span>
      <div class="btrack"><div class="bfill ${{cls}}" style="width:${{w.toFixed(1)}}%"></div></div>
      <span style="text-align:right">${{(r.prob * 100).toFixed(1)}}%</span>
    </div>`;
  }}).join("");
}}

function renderInspector() {{
  const p = DATA.prompts[activeIdx];
  const t = p.tokens[activeTok];
  if (!t) return;
  const badge = t.top1_flip
    ? `<span class="flip-badge">FLIP: ${{esc(t.base_top1)}} → ${{esc(t.cand_top1)}}</span>`
    : `<span class="ok-badge">MATCH</span>`;
  document.getElementById("inspector").innerHTML = `
    <h3><span>Token #${{t.pos}}</span>${{badge}}</h3>
    <div class="stat-grid">
      <div class="stat"><div class="v">${{t.kl.toFixed(3)}}</div><div class="l">KL (nats)</div></div>
      <div class="stat"><div class="v">${{t.js.toFixed(3)}}</div><div class="l">JS (nats)</div></div>
      <div class="stat"><div class="v">${{(t.entropy_delta >= 0 ? "+" : "") + t.entropy_delta.toFixed(3)}}</div><div class="l">Δ Entropy</div></div>
    </div>
    <div class="dist-head">${{esc(lb.base)}} Top-5 Distribution</div>
    ${{renderBars(t.base_top_k, "")}}
    <div class="dist-head">${{esc(lb.cand)}} Top-5 Distribution</div>
    ${{renderBars(t.cand_top_k, t.top1_flip ? "flip" : "cand")}}
    <p style="font-size:12px;color:var(--muted);margin:14px 0 0;">
      Baseline top-1 <code>${{esc(t.base_top1)}}</code> probability shifted from
      <strong>${{(t.base_top1_prob*100).toFixed(1)}}%</strong> →
      <strong>${{(t.cand_prob_of_base_top1*100).toFixed(1)}}%</strong>
      ${{t.cand_rank_of_base_top1 ? `(rank #${{t.cand_rank_of_base_top1}})` : "(dropped outside top-k)"}}.
    </p>
  `;
}}

function renderPrompt() {{
  const p = DATA.prompts[activeIdx];
  document.querySelectorAll(".tab").forEach((el, idx) => el.classList.toggle("active", idx === activeIdx));
  document.getElementById("prompt-box").innerHTML =
    `<div><strong>[${{esc(p.id)}} · ${{esc(p.category)}}]</strong> ${{esc(p.prompt)}}</div>` +
    (p.expected ? `<div style="margin-top:4px;font-size:12px;color:var(--muted)">Expected: <code>${{esc(p.expected)}}</code> · ${{esc(lb.base)}}: <code>${{esc(p.base_output)}}</code> · ${{esc(lb.cand)}}: <code>${{esc(p.cand_output)}}</code></div>` : "");
  document.getElementById("stream").innerHTML = p.tokens.map((t, i) => {{
    const cls = (t.top1_flip || t.kl >= DATA.kl_threshold) ? "high" : (t.kl >= 0.10 ? "mid" : "low");
    const sel = i === activeTok ? "selected" : "";
    const tag = t.top1_flip ? "FLIP" : t.kl.toFixed(2);
    return `<button type="button" class="tok ${{cls}} ${{sel}}" data-i="${{i}}">
      <span>${{esc(t.base_token)}}</span><small>${{tag}}</small>
    </button>`;
  }}).join("");
  document.querySelectorAll(".tok").forEach(btn => {{
    btn.addEventListener("click", () => {{
      activeTok = Number(btn.dataset.i);
      renderPrompt();
      renderInspector();
    }});
  }});
}}

document.getElementById("tabs").innerHTML = DATA.prompts.map((p, idx) =>
  `<button type="button" class="tab ${{idx===0?'active':''}}" data-p="${{idx}}">${{esc(p.id)}} · ${{esc(p.category)}}</button>`
).join("");
document.querySelectorAll(".tab").forEach(btn => {{
  btn.addEventListener("click", () => {{
    activeIdx = Number(btn.dataset.p);
    // Jump directly to the highest-KL token for instant insight.
    const toks = DATA.prompts[activeIdx].tokens;
    let best = 0;
    for (let i = 1; i < toks.length; i++) if (toks[i].kl > toks[best].kl) best = i;
    activeTok = best;
    renderPrompt();
    renderInspector();
  }});
}});

// Open on the most dramatic token shift on initial load.
const initToks = DATA.prompts[0]?.tokens || [];
for (let i = 1; i < initToks.length; i++) if (initToks[i].kl > initToks[activeTok].kl) activeTok = i;
renderPrompt();
renderInspector();
</script>
</body>
</html>
"""
