# EvolveRes Agent Guide

Use this repository to initialize and maintain academic literature radar projects.

## Local Commands

- `python3 -m evolveres --help`
- `python3 -m evolveres init --project "/path/to/project" --field "field description"`
- `python3 -m evolveres field --field "field description"`
- `python3 -m evolveres report --project "/path/to/project" --cadence daily`
- `python3 -m evolveres canvas --project "/path/to/project"`
- `python3 -m evolveres doctor --project "/path/to/project"`

## Research Workflow

When running a literature update, read `config/evolveres.json`, JSONL indexes, thread notes, and the latest report first.

Do not create vague topic threads. Use concrete mechanism threads with evidence:

```text
technical mechanism + research difficulty + paper lineage evidence
```

Every report should identify what changed, why it matters, which lineage moved, what became more or less plausible, and what to read or test next.

## Code Guidelines

Keep the CLI dependency-free unless a dependency is clearly necessary. Prefer standard-library utilities and JSONL/Markdown formats so Codex, Claude, OpenClaw, and other agents can operate on the same project.
