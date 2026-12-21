"""facet — Quantization collapse analyzer & interactive token-probability X-ray."""

from facet.divergence import compare_runs, compare_token, entropy, js_divergence, kl_divergence
from facet.schemas import PromptTrace, TokenStep, load_traces, save_traces
from facet.scoring import load_prompts, score_output, score_traces, validate_prompts
from facet.xray import render_xray_html

__version__ = "0.1.1"

__all__ = [
    "PromptTrace",
    "TokenStep",
    "__version__",
    "compare_runs",
    "compare_token",
    "entropy",
    "js_divergence",
    "kl_divergence",
    "load_prompts",
    "load_traces",
    "render_xray_html",
    "save_traces",
    "score_output",
    "score_traces",
    "validate_prompts",
]
