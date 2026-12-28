"""Zero-dependency HTTP API runner for GGUF / llama-server / vLLM / Ollama / OpenAI-compatible backends.

Uses only Python stdlib (`urllib`, `json`, `math`, `time`) so `facet run-api`
works out of the box with zero extra dependencies against:
  - `llama-server` (`--backend llama-cpp`) — exact `token_id` teacher-forced scoring.
  - `vLLM` (`--backend vllm`) — OpenAI-compat `/v1/chat/completions` free-gen &
    `/v1/completions` `echo: true` teacher-forced scoring.
  - `Ollama` (`--backend ollama`) — `/v1/chat/completions` logprobs with automatic
    fallback to native `/api/chat` when logprobs are omitted.
  - OpenAI-compatible servers (`--backend openai`) — greedy free-gen logprobs.
"""

from __future__ import annotations

import json
import math
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable, Literal

from facet.schemas import PromptTrace, TokenStep, load_traces, save_traces
from facet.scoring import load_prompts, score_output

ApiBackend = Literal["llama-cpp", "openai", "vllm", "ollama"]
PostFn = Callable[[str, dict[str, Any], dict[str, str], float], dict[str, Any]]


def _default_post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: float) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **headers}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {url}: {body[:400]}") from exc


def _safe_exp(logprob: float | None, fallback: float = 0.0) -> float:
    if logprob is None:
        return float(fallback)
    try:
        val = float(logprob)
    except (TypeError, ValueError):
        return float(fallback)
    if val < -50.0:
        return 0.0
    return float(min(1.0, math.exp(val)))


def parse_openai_logprobs(content_items: list[dict[str, Any]], *, top_k: int = 5) -> list[TokenStep]:
    """Parse OpenAI `/v1/chat/completions` `choices[0].logprobs.content` items."""
    steps: list[TokenStep] = []
    for pos, item in enumerate(content_items):
        tok = str(item.get("token", ""))
        prob = _safe_exp(item.get("logprob"))
        raw_top = item.get("top_logprobs") or []
        top_list: list[dict[str, Any]] = []
        for cand in raw_top[:top_k]:
            top_list.append({"token": str(cand.get("token", "")), "prob": _safe_exp(cand.get("logprob"))})
        if not top_list:
            top_list.append({"token": tok, "prob": prob})
        tid = item.get("id")
        steps.append(
            TokenStep(
                pos=pos,
                token=tok,
                token_id=int(tid) if isinstance(tid, int) else None,
                prob=prob,
                top_k=top_list,
            )
        )
    return steps


def parse_llama_completion_probs(
    prob_items: list[dict[str, Any]],
    *,
    top_k: int = 5,
    start_pos: int = 0,
) -> list[TokenStep]:
    """Parse `llama-server` `/completion` `completion_probabilities` entries.

    Handles both `top_probs` (linear probabilities in recent builds) and
    `top_logprobs` (log-probabilities in OpenAI-compat style).
    """
    steps: list[TokenStep] = []
    for offset, item in enumerate(prob_items):
        tok = str(item.get("token", item.get("content", "")))
        tid = item.get("id")
        top_list: list[dict[str, Any]] = []
        if "top_probs" in item and isinstance(item["top_probs"], list):
            for cand in item["top_probs"][:top_k]:
                c_tok = str(cand.get("token", cand.get("content", "")))
                c_prob = float(cand.get("prob", 0.0))
                top_list.append({"token": c_tok, "prob": c_prob})
            if "prob" in item:
                prob = float(item["prob"])
            else:
                prob = next((c["prob"] for c in top_list if c["token"] == tok), top_list[0]["prob"] if top_list else 0.0)
        elif "top_logprobs" in item and isinstance(item["top_logprobs"], list):
            for cand in item["top_logprobs"][:top_k]:
                c_tok = str(cand.get("token", cand.get("content", "")))
                c_prob = _safe_exp(cand.get("logprob"))
                top_list.append({"token": c_tok, "prob": c_prob})
            prob = _safe_exp(item.get("logprob"), fallback=top_list[0]["prob"] if top_list else 0.0)
        else:
            prob = float(item.get("prob", _safe_exp(item.get("logprob"))))
            top_list.append({"token": tok, "prob": prob})
        steps.append(
            TokenStep(
                pos=start_pos + offset,
                token=tok,
                token_id=int(tid) if isinstance(tid, int) else None,
                prob=prob,
                top_k=top_list,
            )
        )
    return steps


def _apply_llama_template(
    base_url: str,
    prompt_text: str,
    use_chat_template: bool,
    headers: dict[str, str],
    post_fn: PostFn,
    timeout: float,
) -> str:
    if not use_chat_template:
        return prompt_text
    try:
        res = post_fn(
            f"{base_url}/apply-template",
            {"messages": [{"role": "user", "content": prompt_text}]},
            headers,
            timeout,
        )
        formatted = res.get("prompt")
        if isinstance(formatted, str) and formatted:
            return formatted
    except Exception:
        pass
    return prompt_text


def _tokenize_llama(
    base_url: str,
    text: str,
    headers: dict[str, str],
    post_fn: PostFn,
    timeout: float,
    *,
    add_special: bool = False,
) -> list[int]:
    res = post_fn(
        f"{base_url}/tokenize",
        {"content": text, "add_special": add_special, "with_pieces": False},
        headers,
        timeout,
    )
    toks = res.get("tokens")
    if not isinstance(toks, list):
        raise RuntimeError(f"Unexpected /tokenize response: {res}")
    return [int(t) for t in toks]


def parse_vllm_echo_logprobs(
    logprobs_obj: dict[str, Any],
    base_steps: list[TokenStep],
    *,
    top_k: int = 5,
) -> list[TokenStep]:
    """Align tail `len(base_steps)` entries from vLLM `/v1/completions` `echo=True` response."""
    tokens = logprobs_obj.get("tokens") or []
    token_lps = logprobs_obj.get("token_logprobs") or []
    top_lps = logprobs_obj.get("top_logprobs") or []
    n = len(base_steps)
    start = max(0, len(tokens) - n)
    steps: list[TokenStep] = []
    for pos, base_step in enumerate(base_steps):
        idx = start + pos
        base_tok = base_step.token
        tid = base_step.token_id
        if idx >= len(tokens):
            steps.append(TokenStep(pos=pos, token=base_tok, token_id=tid, prob=0.0, top_k=[{"token": base_tok, "prob": 0.0}]))
            continue
        tok_str = str(tokens[idx])
        top_map = top_lps[idx] if idx < len(top_lps) and isinstance(top_lps[idx], dict) else {}
        top_items = sorted(
            ({"token": str(k), "prob": _safe_exp(v)} for k, v in top_map.items()),
            key=lambda x: x["prob"],
            reverse=True,
        )[:top_k]
        raw_lp = token_lps[idx] if idx < len(token_lps) else None
        if base_tok in top_map:
            prob = _safe_exp(top_map[base_tok])
        elif tok_str == base_tok and raw_lp is not None:
            prob = _safe_exp(raw_lp)
        else:
            prob = 0.0
        if not top_items:
            top_items = [{"token": tok_str, "prob": _safe_exp(raw_lp)}]
        steps.append(TokenStep(pos=pos, token=base_tok, token_id=tid, prob=prob, top_k=top_items))
    return steps


def run_api_trace(
    base_url: str,
    model_id: str,
    prompts_path: str | Path,
    out_path: str | Path,
    *,
    precision: str = "api",
    backend: ApiBackend = "llama-cpp",
    max_new_tokens: int = 64,
    top_k: int = 5,
    teacher_forcing_from: str | Path | None = None,
    use_chat_template: bool = True,
    api_key: str | None = None,
    vram_mb: float = 0.0,
    timeout: float = 180.0,
    progress_every: int = 20,
    post_fn: PostFn | None = None,
) -> list[PromptTrace]:
    """Run greedy decoding (or teacher-forced scoring for `llama-cpp`) over HTTP API."""
    url = base_url.rstrip("/")
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
    do_post = post_fn or _default_post_json

    prompts = load_prompts(prompts_path)
    teacher_map: dict[str, list[TokenStep]] = {}
    if teacher_forcing_from:
        if backend not in ("llama-cpp", "vllm"):
            raise ValueError("--teacher-forcing-from is currently supported with --backend llama-cpp or vllm")
        for tr in load_traces(teacher_forcing_from):
            teacher_map[tr.id] = list(tr.tokens)

    traces: list[PromptTrace] = []
    run_start = time.perf_counter()
    total = len(prompts)

    for idx, item in enumerate(prompts, start=1):
        pid = str(item["id"])
        category = str(item.get("category", "uncategorized"))
        raw_prompt = str(item["prompt"])
        expected = str(item.get("expected", ""))
        t0 = time.perf_counter()
        teacher_mode = False
        missing_prob_pos: list[int] = []
        omitted_prob_pos: list[int] = []

        if backend == "llama-cpp" and pid in teacher_map and teacher_map[pid]:
            teacher_mode = True
            base_steps = teacher_map[pid]
            formatted = _apply_llama_template(url, raw_prompt, use_chat_template, headers, do_post, timeout)
            prompt_ids = _tokenize_llama(url, formatted, headers, do_post, timeout, add_special=True)
            if all(s.token_id is not None for s in base_steps):
                target_ids = [int(s.token_id) for s in base_steps]
            else:
                target_ids = _tokenize_llama(url, "".join(s.token for s in base_steps), headers, do_post, timeout, add_special=False)

            # Exact 1:1 teacher-forced alignment using llama-server KV-cache prefix reuse
            # (`cache_prompt=True`, `n_predict=1`). Verified max prob diff ~4e-5 vs free-gen.
            steps = []
            for pos, tid in enumerate(target_ids):
                payload = {
                    "prompt": prompt_ids + target_ids[:pos],
                    "n_predict": 1,
                    "n_probs": top_k,
                    "temperature": 0.0,
                    "ignore_eos": True,
                    "cache_prompt": True,
                    "return_tokens": True,
                    "stream": False,
                }
                res = do_post(f"{url}/completion", payload, headers, timeout)
                prob_items = res.get("completion_probabilities") or []
                base_tok = base_steps[pos].token
                raw_toks = res.get("tokens") or []
                pred_id = int(raw_toks[0]) if raw_toks and isinstance(raw_toks[0], int) else None
                if not prob_items:
                    # llama-server omits completion_probabilities for incomplete UTF-8 byte tokens.
                    missing_prob_pos.append(pos)
                    if pred_id == tid:
                        steps.append(
                            TokenStep(
                                pos=pos,
                                token=base_tok,
                                token_id=tid,
                                prob=1.0,
                                top_k=[{"token": base_tok, "prob": 1.0}],
                            )
                        )
                    else:
                        pred_tok = f"<byte:{pred_id}>" if pred_id is not None else str(res.get("content") or "\ufffd")
                        steps.append(
                            TokenStep(
                                pos=pos,
                                token=base_tok,
                                token_id=tid,
                                prob=0.0,
                                top_k=[{"token": pred_tok, "prob": 1.0}],
                            )
                        )
                    continue
                raw_item = prob_items[0]
                parsed = parse_llama_completion_probs([raw_item], top_k=top_k, start_pos=pos)[0]
                if base_tok.startswith("<byte:") and pred_id == tid:
                    steps.append(
                        TokenStep(
                            pos=pos,
                            token=base_tok,
                            token_id=tid,
                            prob=1.0,
                            top_k=[{"token": base_tok, "prob": 1.0}],
                        )
                    )
                    continue
                # Find the probability the candidate assigns to the EXACT baseline token (by id first, then text).
                cand_list = raw_item.get("top_probs") or raw_item.get("top_logprobs") or []
                matched_prob = 0.0
                for cand in cand_list:
                    c_id = cand.get("id")
                    c_tok = str(cand.get("token", cand.get("content", "")))
                    if (isinstance(c_id, int) and c_id == tid) or (not base_tok.startswith("<byte:") and c_tok == base_tok):
                        matched_prob = (
                            float(cand["prob"]) if "prob" in cand else _safe_exp(cand.get("logprob"))
                        )
                        break
                steps.append(
                    TokenStep(
                        pos=pos,
                        token=base_tok,
                        token_id=tid,
                        prob=matched_prob,
                        top_k=parsed.top_k,
                    )
                )
            elapsed = max(1e-6, time.perf_counter() - t0)
            output_text = "".join(s.token for s in steps)
            tps = len(target_ids) / elapsed
            ttft_ms = elapsed * 1000.0
            passed = None
        elif backend == "llama-cpp":
            formatted = _apply_llama_template(url, raw_prompt, use_chat_template, headers, do_post, timeout)
            prompt_ids = _tokenize_llama(url, formatted, headers, do_post, timeout, add_special=True)
            payload = {
                "prompt": prompt_ids,
                "n_predict": max_new_tokens,
                "n_probs": top_k,
                "temperature": 0.0,
                "seed": 0,
                "cache_prompt": False,
                "return_tokens": True,
                "stream": False,
            }
            res = do_post(f"{url}/completion", payload, headers, timeout)
            elapsed = max(1e-6, time.perf_counter() - t0)
            prob_items = res.get("completion_probabilities") or []
            ret_tokens = res.get("tokens") or []
            if ret_tokens:
                # Iterate over ground-truth `ret_tokens` so omitted invalid-UTF-8 byte pieces
                # in `completion_probabilities` never shift downstream token positions.
                steps = []
                p_idx = 0
                for pos, raw_tid in enumerate(ret_tokens):
                    tid = int(raw_tid)
                    item_id = prob_items[p_idx].get("id") if p_idx < len(prob_items) else None
                    if p_idx < len(prob_items) and (item_id == tid or item_id is None):
                        parsed = parse_llama_completion_probs([prob_items[p_idx]], top_k=top_k, start_pos=pos)[0]
                        if parsed.token_id is None:
                            parsed.token_id = tid
                        steps.append(parsed)
                        p_idx += 1
                    else:
                        omitted_prob_pos.append(pos)
                        placeholder = f"<byte:{tid}>"
                        steps.append(
                            TokenStep(
                                pos=pos,
                                token=placeholder,
                                token_id=tid,
                                prob=1.0,
                                top_k=[{"token": placeholder, "prob": 1.0}],
                            )
                        )
            else:
                steps = parse_llama_completion_probs(prob_items, top_k=top_k)
            output_text = str(res.get("content", ""))
            timings = res.get("timings") or {}
            tps = float(timings.get("predicted_per_second") or (len(steps) / elapsed))
            ttft_ms = float(timings.get("prompt_ms") or (elapsed * 1000.0))
            passed = (
                score_output(category, output_text, expected, accepted=item.get("accepted"), meta=item.get("meta"))
                if expected
                else None
            )
        elif backend == "vllm" and pid in teacher_map and teacher_map[pid]:
            teacher_mode = True
            base_steps = teacher_map[pid]
            target_text = "".join(s.token for s in base_steps)
            payload = {
                "model": model_id,
                "prompt": raw_prompt + target_text,
                "max_tokens": 0,
                "echo": True,
                "logprobs": top_k,
                "temperature": 0.0,
            }
            res = do_post(f"{url}/v1/completions", payload, headers, timeout)
            elapsed = max(1e-6, time.perf_counter() - t0)
            choice = (res.get("choices") or [{}])[0]
            lp_obj = choice.get("logprobs") or {}
            steps = parse_vllm_echo_logprobs(lp_obj, base_steps, top_k=top_k)
            output_text = target_text
            tps = len(steps) / elapsed
            ttft_ms = elapsed * 1000.0
            passed = None
        elif backend == "ollama":
            use_fallback = False
            res = {}
            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": raw_prompt}],
                "temperature": 0.0,
                "max_tokens": max_new_tokens,
                "logprobs": True,
                "top_logprobs": top_k,
                "seed": 0,
            }
            try:
                res = do_post(f"{url}/v1/chat/completions", payload, headers, timeout)
                choice = (res.get("choices") or [{}])[0]
                content_lp = (choice.get("logprobs") or {}).get("content") or []
                if content_lp:
                    elapsed = max(1e-6, time.perf_counter() - t0)
                    msg = choice.get("message") or {}
                    output_text = str(msg.get("content", ""))
                    steps = parse_openai_logprobs(content_lp, top_k=top_k)
                    tps = len(steps) / elapsed
                    ttft_ms = elapsed * 1000.0
                else:
                    use_fallback = True
            except RuntimeError as exc:
                if "HTTP 400" in str(exc) or "HTTP 404" in str(exc):
                    use_fallback = True
                else:
                    raise
            if use_fallback:
                chat_payload = {
                    "model": model_id,
                    "messages": [{"role": "user", "content": raw_prompt}],
                    "stream": False,
                    "options": {"temperature": 0.0, "num_predict": max_new_tokens, "seed": 0},
                }
                res = do_post(f"{url}/api/chat", chat_payload, headers, timeout)
                elapsed = max(1e-6, time.perf_counter() - t0)
                output_text = str((res.get("message") or {}).get("content", ""))
                steps = []
                eval_count = float(res.get("eval_count") or 0.0)
                eval_ns = float(res.get("eval_duration") or 0.0)
                prompt_ns = float(res.get("prompt_eval_duration") or 0.0)
                tps = (eval_count / (eval_ns / 1e9)) if eval_ns > 0 and eval_count > 0 else 0.0
                ttft_ms = (prompt_ns / 1e6) if prompt_ns > 0 else (elapsed * 1000.0)
                omitted_prob_pos = [-1]
            passed = (
                score_output(category, output_text, expected, accepted=item.get("accepted"), meta=item.get("meta"))
                if expected
                else None
            )
        else:
            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": raw_prompt}],
                "temperature": 0.0,
                "max_tokens": max_new_tokens,
                "logprobs": True,
                "top_logprobs": top_k,
                "seed": 0,
            }
            res = do_post(f"{url}/v1/chat/completions", payload, headers, timeout)
            elapsed = max(1e-6, time.perf_counter() - t0)
            choice = (res.get("choices") or [{}])[0]
            msg = choice.get("message") or {}
            output_text = str(msg.get("content", ""))
            content_lp = (choice.get("logprobs") or {}).get("content") or []
            steps = parse_openai_logprobs(content_lp, top_k=top_k)
            tps = len(steps) / elapsed
            ttft_ms = elapsed * 1000.0
            passed = (
                score_output(category, output_text, expected, accepted=item.get("accepted"), meta=item.get("meta"))
                if expected
                else None
            )

        traces.append(
            PromptTrace(
                id=pid,
                category=category,
                model=model_id,
                precision=precision,
                prompt=raw_prompt,
                output=output_text,
                ttft_ms=round(ttft_ms, 2),
                tps=round(tps, 2),
                vram_mb=round(float(vram_mb), 1),
                synthetic=False,
                passed=passed,
                expected=expected,
                tokens=steps,
                meta={
                    "backend": backend,
                    "teacher_forced": teacher_mode,
                    "chat_template": use_chat_template,
                    "base_url": url,
                    **({"missing_prob_positions": missing_prob_pos} if teacher_mode and missing_prob_pos else {}),
                    **({"omitted_prob_positions": omitted_prob_pos} if not teacher_mode and omitted_prob_pos and omitted_prob_pos != [-1] else {}),
                    **({"ollama_fallback": True} if omitted_prob_pos == [-1] else {}),
                    **dict(item.get("meta", {})),
                },
            )
        )

        if progress_every and (idx % progress_every == 0 or idx == total):
            wall = time.perf_counter() - run_start
            eta = (wall / idx) * (total - idx)
            print(f"[{idx}/{total}] {model_id} ({precision}, {backend}) elapsed={wall:.1f}s eta={eta:.1f}s")

    save_traces(traces, out_path)
    return traces
