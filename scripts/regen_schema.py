#!/usr/bin/env python3
"""Regenerate the committed JSON Schema from the Pydantic models.

Writes ``scholargt/generated/schema.json``. Run this whenever the schema
models change:

    uv run python scripts/regen_schema.py

CI verifies (via ``scripts/check_schema.py``) that the committed file matches
the output of this script, so a forgotten regeneration fails the build.
"""

from __future__ import annotations

from scholargt.validation.schema_gen import write_schema


def main() -> None:
    path = write_schema()
    print(f"Regenerated schema at {path}")


if __name__ == "__main__":
    main()
