"""facet — Quantization collapse analyzer & interactive token-probability X-ray."""

from facet.divergence import compare_runs, compare_token, entropy, js_divergence, kl_divergence
from facet.schemas import PromptTrace, TokenStep, load_traces, save_traces
from facet.xray import render_xray_html

__version__ = "0.1.0"

__all__ = [
    "PromptTrace",
    "TokenStep",
    "__version__",
    "compare_runs",
    "compare_token",
    "entropy",
    "js_divergence",
    "kl_divergence",
    "load_traces",
    "render_xray_html",
    "save_traces",
]
