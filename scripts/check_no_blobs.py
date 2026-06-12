#!/usr/bin/env python3
"""CI guard: reject any *.pdf file or any tracked file larger than 1 MiB.

The schema repo is a pure-text contract repo. Corpus PDFs, GT-B artifacts, and
binary blobs must never land here (see agentic-ocr PLAN.md 11.5). This guard
walks every git-tracked file and fails the build on:

  - any path ending in ``.pdf`` (case-insensitive), or
  - any file whose size exceeds the 1 MiB limit.

Run locally with:  uv run python scripts/check_no_blobs.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

LIMIT_BYTES = 1024 * 1024  # 1 MiB


def tracked_files() -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "-z"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [Path(p) for p in out.split("\0") if p]


def main() -> int:
    failures: list[str] = []
    for path in tracked_files():
        if path.suffix.lower() == ".pdf":
            failures.append(f"PDF file is forbidden: {path}")
            continue
        if not path.is_file():
            continue
        size = path.stat().st_size
        if size > LIMIT_BYTES:
            failures.append(f"File exceeds 1 MiB ({size} bytes): {path}")

    if failures:
        print("FAIL: blob guard rejected the following files:", file=sys.stderr)
        for f in failures:
            print(f"  - {f}", file=sys.stderr)
        return 1

    print("OK: no PDFs and no files over 1 MiB.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
