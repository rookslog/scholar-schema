#!/usr/bin/env python3
"""CI guard: the committed schema.json must match regeneration.

Regenerates the JSON Schema in memory and compares it to the committed
``scholargt/generated/schema.json``.

Comparison strategy
-------------------
1. **Byte-identical** is the primary contract. ``generate_schema()`` is
   deterministic given a pinned Pydantic (==2.12.5 in pyproject.toml), and
   ``write_schema`` serializes with ``json.dumps(..., indent=2) + "\\n"``.
   We compare the freshly serialized bytes against the committed bytes.
2. **Semantic JSON equality** is the fallback diagnostic. If bytes differ, we
   re-load both as JSON and compare the parsed objects. If they are equal as
   data (only whitespace/key-order noise differs), we report that distinctly so
   a maintainer can tell "stale schema" from "harmless formatting drift".

Exit codes:
    0 - committed schema is byte-identical to regeneration (the green path)
    1 - committed schema is stale (semantically different) -> run regen_schema.py
    2 - schema differs only in serialization (semantically equal but not
        byte-identical) -> pin/serialization regression, investigate
"""

from __future__ import annotations

import json
import sys

from scholargt.validation.schema_gen import DEFAULT_SCHEMA_PATH, generate_schema


def main() -> int:
    committed_bytes = DEFAULT_SCHEMA_PATH.read_text()
    regenerated_bytes = json.dumps(generate_schema(), indent=2) + "\n"

    if committed_bytes == regenerated_bytes:
        print(f"OK: {DEFAULT_SCHEMA_PATH} is byte-identical to regeneration.")
        return 0

    committed_obj = json.loads(committed_bytes)
    regenerated_obj = json.loads(regenerated_bytes)

    if committed_obj == regenerated_obj:
        print(
            "WARN: committed schema is semantically equal but NOT byte-identical.\n"
            "      This usually means a Pydantic/serialization version drift.\n"
            "      Regenerate with: uv run python scripts/regen_schema.py",
            file=sys.stderr,
        )
        return 2

    print(
        "FAIL: committed schema.json is STALE.\n"
        f"      {DEFAULT_SCHEMA_PATH} does not match the current models.\n"
        "      Regenerate and commit: uv run python scripts/regen_schema.py",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
