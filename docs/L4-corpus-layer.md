# L4 — Corpus / Discourse Layer (stub)

> **Status: T4 design review pending — see [`agentic-ocr` PLAN.md §4](https://github.com/loganrooks/agentic-ocr).**
> This document is a placeholder. No L4 models exist in this repo yet. Do not
> build against anything described here until the design review lands.

## Why this layer is new

The schema in this repo (`SCHEMA_VERSION 2.0.0`) covers layers **L0–L3**:

- **L0 Facsimile** — page images, dimensions, page labels, bboxes.
- **L1 Transcription** — text per region with confidence + provenance.
- **L2 Logical structure** — sections, reading order across registers, anchored
  footnotes, block quotes, dehyphenation.
- **L3 Scholarly semantics** — citations, marginal reference systems, apparatus,
  emphasis, *sous rature*, per-span language/script tags.

Cross-document linkage was **explicitly removed from scholargt v2.0.0** as a
"corpus layer concern" (see the header of `scholargt/schema/document.py`). The
project's core goals — discourse mapping and cross-text connection
visualization — require exactly that removed layer. So L4 is **ours to design**,
on top of the document objects, never entangled with extraction.

## What L4 must eventually carry (per PLAN.md §3–§4)

- **Works registry** — stable identities for works/editions.
- **Resolved bibliographies** — `BibEntry` / `Citation` objects resolved to
  works in the registry.
- **Detected quotations** — quotations found and linked across texts (the
  substrate for connection mapping).
- **Concept indexing** — the discourse-mapping substrate.

## Design rules carried from the plan

- L4 is a **separate store built on top of** document objects; extraction never
  depends on it (PLAN.md §4).
- Output contracts (JSON Schema) live adjacent to the generation step.
- Like every interface in this project, L4 freezes only after a **T4 design
  review**: written design doc + independent critic red-team in fresh context +
  maintainer sign-off (PLAN.md §11.3).

## Open questions (for the design review)

- Identity/addressing scheme for works and spans across documents.
- How quotation detection results are stored and versioned independently of the
  documents they link.
- Whether L4 ships in this repo's schema package or as a sibling contract.
