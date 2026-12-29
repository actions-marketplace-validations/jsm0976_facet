"""Generate the 30-prompt code correctness suite (`code_diagnostic_v1.jsonl`)."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_rows() -> list[dict]:
    items = [
        ("CD01", "Write a Python function `add(a, b)` that returns the sum of two numbers.", "def add", ["def add", "return"]),
        ("CD02", "Write a SQL query selecting all columns from `users` where `age >= 18`.", "SELECT * FROM users WHERE age >= 18", ["SELECT", "FROM users", "age >= 18"]),
        ("CD03", "Write a Python list comprehension producing squares of even numbers in `range(10)`.", "[x*x for x in range(10) if x % 2 == 0]", ["for", "in range(10)", "% 2 == 0"]),
        ("CD04", "Write a Python expression that safely gets key `'timeout'` from dict `cfg` with default `30`.", "cfg.get('timeout', 30)", ["cfg.get", "timeout", "30"]),
        ("CD05", "Write a SQL query counting rows per `status` in table `orders`.", "GROUP BY status", ["SELECT", "COUNT(", "FROM orders", "GROUP BY status"]),
        ("CD06", "Write a Python function `is_palindrome(s)` returning True if `s` equals its reverse.", "s == s[::-1]", ["def is_palindrome", "[::-1]"]),
        ("CD07", "Write a regex pattern matching an ISO date `YYYY-MM-DD`.", r"\d{4}-\d{2}-\d{2}", [r"\d{4}-\d{2}-\d{2}"]),
        ("CD08", "Write a Python snippet opening `data.txt` safely with UTF-8 encoding using a context manager.", "with open", ["with open", "utf-8"]),
        ("CD09", "Write a SQL `LEFT JOIN` between `orders o` and `users u` on `o.user_id = u.id`.", "LEFT JOIN users", ["LEFT JOIN", "o.user_id = u.id"]),
        ("CD10", "Write a Python function `clamp(x, lo, hi)` bounding `x` to `[lo, hi]`.", "max(lo, min(x, hi))", ["def clamp", "min(", "max("]),
        ("CD11", "Fix this Python bug: `def f(items=[]): items.append(1); return items`. Use `None` default.", "items=None", ["None", "if items is None"]),
        ("CD12", "Write a Python one-liner to reverse a dictionary's key-value pairs `d`.", "{v: k for k, v in d.items()}", ["d.items()"]),
        ("CD13", "Write a SQL query returning top 5 rows from `logs` ordered by `created_at` descending.", "ORDER BY created_at DESC LIMIT 5", ["ORDER BY created_at DESC", "LIMIT 5"]),
        ("CD14", "Write a Python expression checking if list `nums` is strictly increasing.", "all(", ["all(", "for", "<"]),
        ("CD15", "Write a regex matching a semantic version like `v1.2.3`.", r"v\d+\.\d+\.\d+", [r"\d+\.\d+\.\d+"]),
        ("CD16", "Write a Python function `safe_div(a, b)` returning `0.0` when `b == 0`.", "if b == 0", ["def safe_div", "b == 0"]),
        ("CD17", "Write a SQL query deleting rows from `sessions` where `expired = true`.", "DELETE FROM sessions WHERE expired", ["DELETE FROM sessions", "WHERE"]),
        ("CD18", "Write a Python snippet flattening a 2D list `matrix` using a list comprehension.", "for row in matrix for", ["for row in matrix"]),
        ("CD19", "Write a Python call to serialize dict `obj` to JSON preserving Korean characters.", "ensure_ascii=False", ["json.dumps", "ensure_ascii=False"]),
        ("CD20", "Write a Python expression computing `sorted` of `items` by key `'score'` descending.", "reverse=True", ["sorted(", "reverse=True"]),
        ("CD21", "Write a SQL query finding duplicate `email` values in `accounts`.", "HAVING COUNT(*) > 1", ["GROUP BY email", "HAVING COUNT"]),
        ("CD22", "Write a Python function `chunk(seq, size)` yielding slices of length `size`.", "yield seq[i", ["def chunk", "yield", "range("]),
        ("CD23", "Write a Python snippet checking if `path` exists using `pathlib.Path`.", "Path(", ["Path(", ".exists()"]),
        ("CD24", "Write a SQL `CREATE INDEX` on column `created_at` of table `events`.", "CREATE INDEX", ["CREATE INDEX", "ON events", "created_at"]),
        ("CD25", "Write a Python function `fib(n)` returning the n-th Fibonacci number iteratively.", "def fib", ["def fib", "return"]),
        ("CD26", "Write a regex matching one or more hexadecimal digits.", r"[0-9a-fA-F]+", ["[0-9a-fA-F]+"]),
        ("CD27", "Write a Python expression deduplicating list `xs` while preserving insertion order.", "dict.fromkeys", ["dict.fromkeys"]),
        ("CD28", "Write a SQL query updating `users` to set `active = false` where `id = 42`.", "UPDATE users SET active", ["UPDATE users", "SET", "WHERE id = 42"]),
        ("CD29", "Write a Python function `mean(xs)` handling empty input by returning `0.0`.", "sum(xs) / len(xs)", ["def mean", "len(xs)"]),
        ("CD30", "Write a Python snippet catching `ValueError` specifically in a `try/except` block.", "except ValueError", ["try:", "except ValueError"]),
    ]
    return [
        {"id": pid, "category": "code", "prompt": q, "expected": exp, "meta": {"must_contain": must}}
        for pid, q, exp, must in items
    ]


def main() -> None:
    rows = build_rows()
    text = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n"
    for dest in (ROOT / "examples" / "code_diagnostic_v1.jsonl", ROOT / "src" / "facet" / "data" / "code_diagnostic_v1.jsonl"):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        print(f"wrote {len(rows)} rows to {dest}")


if __name__ == "__main__":
    main()
