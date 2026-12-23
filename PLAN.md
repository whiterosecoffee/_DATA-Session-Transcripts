# BP-META-001 — Plan for the indexing process itself

**Version:** 0.1.0 · **Stage:** first runnable semantic fixture · **Authority:** proposal pending user review

## Objectives

1. Index **the corpus before interpreting it**. Give every message a stable source ID and an honest location status.
2. Extract distinct atomic concepts/propositions independently of turn boundaries.
3. Resolve aliases to canonical stable Bite IDs. Keep chronology, semantics, and presentation separate.
4. Compose references to lower-level reusable Bites; never silently duplicate a concept as unlinked prose.
5. Preserve principal authority, assertions, evidence grade, counterexamples, uncertainty, and changes.
6. Produce Markdown reading paths from JSON; no separate, authoritative Wiki copy.
7. Second pass: revisit *all* passages per concept, reconcile corrections, alternatives, and implications, and certify coverage.

## Repository information architecture

- `README.md`: landing and governance.
- `PLAN.md`: this process plan; itself indexed by `BP:B:0014`.
- `INDEX.md`: human-oriented navigation; not canonical storage.
- `schemas/*.json`: JSON Schema validation interfaces.
- `data/bites.json`: addressable compositional semantic objects.
- `data/sources.json`: source locators with explicit verification state.
- `data/obligations.json`: index progress, gaps and acceptance tests.
- `CONTINUE.md`: reproducible update procedure.

## Two passes

**Pass I: source registration and provisional mapping.** Capture complete source message inventory, nested section anchors, distinct ideas, classes, provenance, relations, and missing coverage. Mark pointers provisional except exact verified offsets. Do not write essays in place of indexing.

**Pass II: conceptual reconciliation.** For each concept, gather all source occurrences, distinguish user authority from assistant extrapolation, compare variants, objections, improvements, boundaries, and evidence; then update canonical objects with explainable version deltas. Do not collapse unresolved alternatives.

## Do not confuse

- **Source location** versus **canonical concept address** versus **presentation heading**.
- **Composition ingredient** (typed dependency) versus **semantic relationship** (can point forward, backward or reciprocally).
- **Stated intention** versus **verified commitment**.
- **Principal-derived authority** versus **interface personality**.
- **Valid schema** versus **true statement**.
- **Public repository** versus **permission to publish conversation contents**.

## Tests / acceptance gates

- Every reference target exists; no duplicated canonical IDs.
- Every `ingredients` ID is lower than its parent in this illustrative fixture (research hypothesis, not universal ontology rule).
- Every source-backed claim declares source ID, locator quality, and attribution.
- For a full-export exhaustive pass, every substantive turn has a registered source or an explicit omission reason.
- Every material user correction has a traceable revision record before promotion to settled canonical authority.
- All JSON parses; JSON Schema validation runs when tooling is available.
- Reconstruction test: traverse ingredients and relations and reconstruct buyer demand → principal-governed representatives → negotiated exchange → evidence and missing-capability ghost node.
- Process-on-itself test: the plan, indexing obligations, authority separation, and future changes are themselves source-addressable objects.

## Initial coverage disclaimer

This initial fixture uses selected accessible turns in the current conversation (BP-CORE-030..035 and later instructions). It is **not** an exhaustive transcript export and does not certify earlier numbered sections BP-CORE-001..029. Future passes must obtain source text and verify anchors before marking corpus coverage complete.

## Decision checkpoints

- D-001: public repo selected by user; no verbatim full transcript publication by default.
- D-002: JSON canonical, Markdown navigation, Mermaid optional; wiki derived if demanded.
- D-003: bootstrap with populated example objects, not empty placeholders masquerading as knowledge.
- D-004: schema and process objects are part of the knowledge graph, but this fixture does not prove full self-hosted logical bootstrapping.
