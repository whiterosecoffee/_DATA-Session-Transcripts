# Workflow — self-indexing methodology

```mermaid
flowchart TD
 S[Authorized source corpus] --> I[Turn and passage index]
 I --> A[Atomic proposition candidates]
 A --> R{Canonical concept already exists?}
 R -- Yes --> L[Link source and revise with lineage]
 R -- No --> N[Allocate stable typed Bite ID]
 L --> G[Typed compositional graph]
 N --> G
 G --> V[Validate schemas, references, provenance]
 V --> C{Coverage and authority audit}
 C -- Gaps --> O[Recorded obligations and provisional locators]
 O --> I
 C -- Accepted --> P[Markdown reading projection]
 P --> D[Depth-focused second pass]
 D --> G
```

This process is itself represented in the graph as `BP:B:0014` and researched as an adaptable proposal, not a settled implementation architecture.
