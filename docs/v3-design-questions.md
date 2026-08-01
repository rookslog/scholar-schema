# Representation-v3 design questions

A register of open design questions for the v3 review (the L0–L3 refinements and the L4
corpus/discourse layer — see `L4-corpus-layer.md` and the schema-freeze note in
`README.md`). Entries here are **inputs to that review, not decisions**: v2.0.0 stays
frozen through Phase 0, and each question names the evidence (typically from E1
pilot-annotation of real material) that should settle it. Append new questions; never
resolve one here — resolutions land as v3 schema changes with this register updated to
point at them.

---

## DQ-1 — Marking vs. meaning: should `SousRature` be first-class?

*Raised 2026-07-31 (operator design question during scriptorium engine-packet review).
Status: OPEN — input to the v3/T4 review, gated on E1 evidence.*

### Current state (v2.0.0, measured)

The schema treats erasure at two levels simultaneously, without a stated doctrine of
which level owns what:

- `STRIKETHROUGH = "strikethrough"` — a region-level label (`scholargt/schema/labels.py:82`),
  i.e. a **graphical fact**;
- `SousRature(GTElement)` with `element_type: Literal["sous_rature"]`
  (`scholargt/schema/semantic.py:268`) — a **named interpretation**, one specific
  scholarly reading of that graphical fact.

### The question

Should author-/tradition-specific reading practices (Derrida's *sous rature*, Heidegger's
*kreuzweise Durchstreichung*, Wittgenstein's revision marks, editorial expunction,
censorship bars) be:

1. **first-class semantic elements** (status quo for sous rature),
2. **a closed graphical *marking* taxonomy + a namespaced semantic interpretation field**
   (e.g. marking `strikethrough` carrying `interpretation: "erasure:sous-rature"` /
   `"edit:deletion"` / `"censor:bar"`), or
3. **a plugin/profile system** (loadable modules registering interpretations, validators,
   render hints)?

### Analysis carried in from the raising discussion

- **The category distinction:** a strikethrough over legible text is *on the page* — an
  extraction system can be scored on recovering it. "Under erasure" is a *reading* of it;
  the same visual marking means authorial deletion in a draft, Derridean erasure, editorial
  expunction in an apparatus, or censorship, depending on corpus and context. A GT contract
  for evaluating extraction should be first-class about the former; baking in one reading
  as a type is a mild category error and an accretion path (each new tradition demands a
  new element, and the document-representation contract drifts toward a
  philosophy-literature ontology).
- **Extension grain:** if extension machinery is wanted, the unit should be the
  **phenomenon** (an "erasure practices" vocabulary serving Derrida *and* Heidegger — the
  former's practice descends from the latter's), not the **author** ("Derrida plugin"),
  which duplicates shared phenomena. "We are dealing with Derrida's works" is a
  corpus/pack fact for the generator and pipeline sides, not a schema fact.
- **Precedent:** TEI solves precisely this split — core elements carry `@rend` (visual
  rendition) separately from semantic attributes such as `@reason`, and
  tradition-specific customization happens through modules/ODD profiles. Unicode makes the
  same cut (combining overlay = presentation; meaning lives elsewhere).
- **Cost of option 3 now:** registries and loadable validators are heavy apparatus for a
  pre-E1 project, and they tax appropriability — every third-party consumer of released GT
  would need the profile registry to interpret the corpus. Option 2 keeps interpretation
  vocabularies as *documented namespaces* without runtime machinery; 3 remains open as a
  later hardening of 2 if profile count grows.
- **Provisional lean (from the raising discussion, explicitly not a decision):** option 2 —
  first-class closed marking taxonomy; namespaced interpretation vocabularies; revisit 3
  only on demonstrated profile proliferation.

### What would settle it (E1-observable)

- Do pilot annotators of real pages (Derrida, Heidegger, critical editions) reach for
  marking-level or interpretation-level categories first, and where do they disagree?
- Does any consumer metric (checker, downstream tool) actually *score* on interpretation,
  or only on marking recovery? A semantic layer nothing scores on belongs in a vocabulary,
  not the core.
- Frequency: how many distinct (marking, interpretation) pairs occur in the pilot corpus?
  ≤ a handful favors option 2's flat field; genuine proliferation reopens 3.
- Renderer test (scriptorium side): does typesetting the phenomena require any
  information option 2 cannot carry? (The 2026-07-31 expressibility spike found v2's
  current elements sufficient for minimal sous-rature and dual-register rendering.)

### Downstream notes

- scriptorium's gate-closure templates render v2.0.0 as frozen; they are deliberately
  minimal so a v3 resolution of this question moves only schema-bridge mapping code, not
  LaTeX.
- If option 2 is adopted, `SousRature` is demoted-with-migration (v2→v3 migration note
  required), and `labels.py`'s marking labels graduate into the closed taxonomy.
