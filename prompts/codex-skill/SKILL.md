---
name: evolveres
description: Run an agentic academic literature radar in a Markdown or Obsidian project. Use when Codex needs to initialize or maintain incremental paper tracking, paper notes, PDF downloads, research-thread maps, hypotheses, questions, reports, and Obsidian canvas files from a user-provided research field.
---

# EvolveRes

Use this skill to maintain an EvolveRes project.

## Start

Read:

- `config/evolveres.json`
- `08-Indexes/papers.jsonl`
- `08-Indexes/relations.jsonl`
- `03-Threads/Thread Index.md`
- latest report for the requested cadence

If the project is missing, initialize it:

```bash
evolveres init --project "/path/to/project" --field "user field"
```

## Workflow

1. Parse the user's field into seed queries, candidate threads, adjacent fields, and exclusions.
2. Search primary academic sources and official PDFs.
3. Deduplicate against existing indexes.
4. Score candidate papers on domain relevance, method relevance, frontier value, lineage value, and read priority.
5. Download arXiv PDFs when available.
6. Create or update paper notes in `02-Papers/paper-notes/`.
7. Update `papers.jsonl` and `relations.jsonl`.
8. Put papers into concrete technical threads. A thread must be a mechanism plus a research difficulty plus evidence.
9. Update open questions, hypotheses, concepts, report files, and canvas maps.

Refresh canvas:

```bash
evolveres canvas --project "/path/to/project"
```

## Quality Bar

Prefer research judgment over paper volume. Reports must explain what changed in the field, what lineage moved, what became more plausible, what became weaker, and what the researcher should do next.
