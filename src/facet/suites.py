"""Built-in diagnostic, calibration, and sample trace suites bundled inside `facet`."""

from __future__ import annotations

import hashlib
import importlib.resources as resources
import tempfile
from pathlib import Path

BUILTIN_SUITES: dict[str, dict[str, str]] = {
    "ko_seed": {
        "filename": "ko_diagnostic_seed.jsonl",
        "kind": "diagnostic",
        "description": "12-prompt Korean smoke-test diagnostic suite (6 axes).",
    },
    "ko_v1": {
        "filename": "ko_diagnostic_v1.jsonl",
        "kind": "diagnostic",
        "description": "180-prompt Korean 6-axis diagnostic suite (30 per axis).",
    },
    "ko_v2": {
        "filename": "ko_diagnostic_v2.jsonl",
        "kind": "diagnostic",
        "description": "60-prompt hard Korean stress suite (10 per axis).",
    },
    "ko_longctx": {
        "filename": "ko_longctx_v1.jsonl",
        "kind": "diagnostic",
        "description": "18-prompt Korean needle-in-a-haystack long-context suite (~1.5K-3.5K tokens).",
    },
    "calib_ko": {
        "filename": "calib_ko_128.jsonl",
        "kind": "calibration",
        "description": "128 Korean calibration prompts (zero leakage vs v1/v2).",
    },
    "calib_en": {
        "filename": "calib_en_128.jsonl",
        "kind": "calibration",
        "description": "128 English calibration prompts (matched to calib_ko).",
    },
    "calib_ko_en": {
        "filename": "calib_ko_en_128.jsonl",
        "kind": "calibration",
        "description": "128 balanced 50:50 KO+EN mixed calibration prompts.",
    },
    "sample_fp16": {
        "filename": "sample_fp16.jsonl",
        "kind": "sample_trace",
        "description": "Sample FP16 baseline trace JSONL for zero-GPU testing.",
    },
    "sample_int4": {
        "filename": "sample_int4.jsonl",
        "kind": "sample_trace",
        "description": "Sample INT4 candidate trace JSONL for zero-GPU testing.",
    },
}

_FILENAME_TO_NAME: dict[str, str] = {meta["filename"].lower(): key for key, meta in BUILTIN_SUITES.items()}


def _materialize_resource(filename: str) -> Path:
    ref = resources.files("facet").joinpath("data").joinpath(filename)
    if not ref.is_file():
        raise FileNotFoundError(f"Bundled suite data file missing: facet/data/{filename}")
    try:
        candidate = Path(str(ref))
        if candidate.is_file():
            return candidate
    except Exception:
        pass
    data = ref.read_bytes()
    digest = hashlib.sha256(data).hexdigest()[:10]
    cache_dir = Path(tempfile.gettempdir()) / "facet_suites"
    cache_dir.mkdir(parents=True, exist_ok=True)
    target = cache_dir / f"{digest}_{filename}"
    if not target.exists():
        target.write_bytes(data)
    return target


def resolve_suite_path(name_or_path: str | Path) -> Path:
    """Resolve either an existing filesystem path or a built-in suite alias/filename."""
    p = Path(name_or_path)
    if p.exists():
        return p
    key = str(name_or_path).strip().lower()
    if key in BUILTIN_SUITES:
        return _materialize_resource(BUILTIN_SUITES[key]["filename"])
    if key in _FILENAME_TO_NAME:
        return _materialize_resource(BUILTIN_SUITES[_FILENAME_TO_NAME[key]]["filename"])
    base_key = Path(key).name
    if base_key in _FILENAME_TO_NAME:
        return _materialize_resource(BUILTIN_SUITES[_FILENAME_TO_NAME[base_key]]["filename"])
    valid = ", ".join(sorted(BUILTIN_SUITES.keys()))
    raise FileNotFoundError(f"Suite or file not found: {name_or_path!r}. Built-in suites: {valid}")


def list_suites() -> list[dict]:
    """Return metadata for all built-in suites bundled with `facet`."""
    rows: list[dict] = []
    for name, meta in BUILTIN_SUITES.items():
        path = _materialize_resource(meta["filename"])
        count = sum(1 for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip())
        rows.append(
            {
                "name": name,
                "filename": meta["filename"],
                "kind": meta["kind"],
                "count": count,
                "description": meta["description"],
                "path": str(path),
            }
        )
    return rows


def render_suites_md(rows: list[dict]) -> str:
    """Render built-in suite metadata as a Markdown table."""
    lines = [
        "# facet Built-in Suites",
        "",
        "| Suite | Kind | Rows | Filename | Description |",
        "| --- | --- | ---: | --- | --- |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['name']}` | `{r['kind']}` | {r['count']} | `{r['filename']}` | {r['description']} |"
        )
    return "\n".join(lines) + "\n"
