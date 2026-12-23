# Bite Pattern AI — Source-Addressable Knowledge Prototype

**Status:** experimental working corpus, v0.1.0. This repository is public. No verbatim session transcript, personal profile, credentials, or private claims should be committed without a separate review.

## Read first

1. [Plan and acceptance criteria](PLAN.md)
2. [Concept and source navigation](INDEX.md)
3. [Canonical object schema](schemas/bite.schema.json) and [source pointer schema](schemas/source-pointer.schema.json)
4. [Populated recursive graph](data/bites.json)
5. [Source pointer register](data/sources.json)
6. [Research/update obligations](data/obligations.json)
7. [Continuation instructions](CONTINUE.md)

The **JSON objects are authoritative for this prototype**; Markdown is a navigable, curated projection. Git commits preserve revisions. External transcript text is not presumed to exist in the repository. Provisional source locations are identified honestly and must be reconciled to immutable transcript hashes/offsets when a complete authorized export is supplied.

## Operating principle

Index sources → atomize distinct claims → link typed, stable objects → validate refs and provenance → reconcile hierarchy/coverage → only then deepen each object. Apply the same process to requirements for this repository.

## GitHub Wiki?

Not initially authoritative: a separate GitHub Wiki Git repository can become a derived reading surface, but would duplicate maintenance and make JSON-to-page cross-link consistency harder. GitHub's regular Markdown browsing supports links; GitHub renders fenced Mermaid in Markdown. Prefer the repository as the single source of truth, with a wiki generated later if reading and editing demand it.
