# scholar-schema

**The ground-truth schema contract for the agentic-OCR project.**

`scholar-schema` defines the typed, versioned representation that scholarly
documents are annotated and extracted into: spatial layout (`PageGT` — regions,
bboxes, reading order, registers) plus cross-page scholarly semantics
(`DocumentGT` — notes, commentary, citations, sections, *sous rature*, marginal
references) with first-class reference systems (Stephanus, Bekker, Akademie,
Diels-Kranz), RTL/bidi support, and per-element `VerificationRecord`s.

It is published as a **standalone repo on purpose**: it is the contract that the
other two repos in the project pin. Per the project plan
([`agentic-ocr` PLAN.md §11.1](https://github.com/loganrooks/agentic-ocr)),
both **`scriptorium`** (the synthetic-corpus generator) and **`agentic-ocr`**
(the pipeline and eval harness) pin an exact version of this repo, and every
eval result records that pin. Schema changes are load-bearing by definition;
keeping them in their own versioned, reviewed repo makes every change a visible
event.

## Status

- **SCHEMA_VERSION: `2.0.0`** (see `scholargt/schema/version.py`). This repo is
  an **extraction, not a redesign** — schema semantics, field definitions, and
  the version are carried over unchanged from the source monorepo.
- Representation-v3 work (the L0–L3 refinements and the **new L4 corpus /
  discourse layer**) will happen *here*, later, under the project's T4 design
  review. See [`docs/L4-corpus-layer.md`](docs/L4-corpus-layer.md); open design
  questions for that review are registered in
  [`docs/v3-design-questions.md`](docs/v3-design-questions.md).

## Provenance

Forked from [`github.com/loganrooks/scholardoc`](https://github.com/loganrooks/scholardoc)
@ `6cdd98b53ca2ac64fee35ab290a1243c134d4432`, branch
`revival/2026-05-audit-and-reset`. Only the `scholargt/` package and its test
suite were extracted; the surrounding monorepo (legacy OCR pipelines, planning
framework) was deliberately left behind.

## Deferred rename note

The Python **import package is still `scholargt`** (e.g. `from scholargt import
PageGT, DocumentGT`). The repo / distribution name is `scholar-schema`. Renaming
the import namespace to match (e.g. `scholar_schema`) is a **deferred
design-review item** — it is a breaking change for every downstream pin, so it
is intentionally *not* done as part of this extraction. Until then:

| | Name |
|---|---|
| Distribution (PyPI / `pip install`) | `scholar-schema` |
| Import package | `scholargt` |

## Install / develop

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --extra dev      # create the venv and install deps
uv run pytest            # run the test suite
uv run ruff check .      # lint
uv run ruff format --check .
uv run mypy              # type-check (config in pyproject.toml)
```

## The generated JSON Schema

`scholargt/generated/schema.json` is a committed, generated artifact: a
JSON Schema (draft 2020-12) covering `PageGT`, `DocumentGT`, and `GTProfile`,
produced from the Pydantic models by `scholargt/validation/schema_gen.py`.
External validators (IDEs, `jsonschema` CLI, CI in the consumer repos) use it
directly.

Regenerate it after any model change:

```bash
uv run python scripts/regen_schema.py
```

CI runs `scripts/check_schema.py`, which fails the build if the committed file
is stale. The contract is **byte-identical** regeneration (Pydantic is pinned to
`==2.12.5` so generation is deterministic); if the bytes ever differ only by
serialization noise, the check distinguishes that case from a genuinely stale
schema. See the script's docstring for exit-code semantics.

## License

Apache-2.0. Copyright 2026 Logan Rooks. See [LICENSE](LICENSE).
