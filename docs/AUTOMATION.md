# Automation

EvolveRes is designed to be called by any scheduler or agent automation.

## Daily Shell Skeleton

```bash
PROJECT="/path/to/your/research-project"
evolveres report --project "$PROJECT" --cadence daily
evolveres canvas --project "$PROJECT"
evolveres doctor --project "$PROJECT"
```

This only creates scaffolds and updates deterministic files. The scholarly update should be performed by an agent using one of the prompts in `prompts/`.

## Agent Task

```text
Use EvolveRes on /path/to/project.
Run the daily literature update. Search for newly relevant papers, download arXiv PDFs when available, update paper notes, update concrete technical threads, refresh canvas maps, and write the daily report.
```

## Weekly / Monthly / Quarterly

Use the same project path:

```bash
evolveres report --project "$PROJECT" --cadence weekly
evolveres report --project "$PROJECT" --cadence monthly
evolveres report --project "$PROJECT" --cadence quarterly
```
