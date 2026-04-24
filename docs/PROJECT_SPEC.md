# EvolveRes Project Spec

EvolveRes separates deterministic project maintenance from scholarly judgment.

The CLI handles:

- directory creation
- templates
- report scaffolds
- JSONL indexes
- Obsidian canvas generation
- basic arXiv querying
- field parsing previews
- project health checks
- agent prompt printing

The agent handles:

- search strategy
- relevance judgment
- paper reading
- technical-thread assignment
- lineage reasoning
- hypothesis generation
- report synthesis

## User Input Contract

Minimum input:

```text
research field
```

Optional input:

```text
must-track topics
excluded topics
preferred sources
report language
Obsidian project directory
```

CLI preview:

```bash
evolveres field --field "your field"
```

## Thread Contract

Do not use broad labels as threads. A thread should be a concrete mechanism and problem line.

Good:

```text
retrieval-augmented long-context policies for partially observed long-horizon tasks
```

Weak:

```text
memory
```

## Relation Index

`08-Indexes/relations.jsonl` stores edges:

```json
{
  "from": "02-Papers/paper-notes/paper-a.md",
  "to": "03-Threads/thread-a.md",
  "relation": "belongs-to-thread",
  "confidence": 0.8,
  "evidence": "The paper uses retrieval context to solve missing historical state.",
  "added": "2026-04-24"
}
```
