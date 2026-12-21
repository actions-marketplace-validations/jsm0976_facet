"""Trace schemas and JSONL I/O for facet."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Sequence


@dataclass
class TokenStep:
    """Single decoded token position with top-k probability distribution."""

    pos: int
    token: str
    prob: float
    top_k: list[dict[str, float | str]] = field(default_factory=list)
    token_id: int | None = None
    # Each top_k entry: {"token": "...", "prob": 0.72}


@dataclass
class PromptTrace:
    """Full generation trace and hardware metrics for one prompt."""

    id: str
    category: str
    model: str
    precision: str
    prompt: str
    output: str
    ttft_ms: float = 0.0
    tps: float = 0.0
    vram_mb: float = 0.0
    ram_mb: float = 0.0
    synthetic: bool = False
    passed: bool | None = None
    expected: str = ""
    tokens: list[TokenStep] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "PromptTrace":
        steps = [
            TokenStep(
                pos=int(t.get("pos", i)),
                token=str(t["token"]),
                prob=float(t.get("prob", 0.0)),
                top_k=[{"token": str(k["token"]), "prob": float(k["prob"])} for k in t.get("top_k", [])],
                token_id=int(t["token_id"]) if t.get("token_id") is not None else None,
            )
            for i, t in enumerate(raw.get("tokens", []))
        ]
        return cls(
            id=str(raw["id"]),
            category=str(raw.get("category", "uncategorized")),
            model=str(raw.get("model", "unknown")),
            precision=str(raw.get("precision", "unknown")),
            prompt=str(raw.get("prompt", "")),
            output=str(raw.get("output", "")),
            ttft_ms=float(raw.get("ttft_ms", 0.0)),
            tps=float(raw.get("tps", 0.0)),
            vram_mb=float(raw.get("vram_mb", 0.0)),
            ram_mb=float(raw.get("ram_mb", 0.0)),
            synthetic=bool(raw.get("synthetic", False)),
            passed=raw.get("passed"),
            expected=str(raw.get("expected", "")),
            tokens=steps,
            meta=dict(raw.get("meta", {})),
        )


def load_traces(path: str | Path) -> list[PromptTrace]:
    """Load prompt traces from a JSONL file (or JSON array)."""
    p = Path(path)
    text = p.read_text(encoding="utf-8").strip()
    if not text:
        return []
    if text.startswith("["):
        return [PromptTrace.from_dict(item) for item in json.loads(text)]
    return [PromptTrace.from_dict(json.loads(line)) for line in text.splitlines() if line.strip()]


def save_traces(traces: Sequence[PromptTrace], path: str | Path) -> None:
    """Write prompt traces as UTF-8 JSONL."""
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(t.to_dict(), ensure_ascii=False) for t in traces]
    dest.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
