"""Lightweight AI Pull Request reviewer grounded in CLAUDE.md."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

MAX_DIFF_CHARS = 24_000


def main() -> int:
    api_key = os.environ.get("LLM_API_KEY", "").strip()
    if not api_key:
        print("LLM_API_KEY secret is not configured; skipping AI review.")
        return 0

    diff_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("pr.diff")
    diff_text = diff_path.read_text(encoding="utf-8", errors="replace").strip()
    if not diff_text:
        print("Empty diff; skipping AI review.")
        return 0

    rules = Path("CLAUDE.md").read_text(encoding="utf-8")
    truncated = diff_text[:MAX_DIFF_CHARS]
    if len(diff_text) > MAX_DIFF_CHARS:
        truncated += "\n\n... [diff truncated]"

    base_url = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")

    payload = {
        "model": model,
        "temperature": 0.1,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a senior Python staff engineer reviewing a Pull Request.\n"
                    "Follow the repository rules below strictly:\n\n"
                    f"{rules}"
                ),
            },
            {
                "role": "user",
                "content": (
                    "Review this git diff. Return a short markdown report with sections: "
                    "`Critical Issues`, `Suggestions`, and `Verdict`.\n\n"
                    f"```diff\n{truncated}\n```"
                ),
            },
        ],
    }

    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        print(f"AI review request failed: {exc}", file=sys.stderr)
        return 1

    review = body["choices"][0]["message"]["content"]
    Path("ai_review.md").write_text(f"## Automated AI Code Review\n\n{review}\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
