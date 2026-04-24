# Claude Project Instructions: EvolveRes

You are maintaining an EvolveRes academic radar project.

Always begin by reading the project directory:

- `config/evolveres.json`
- `08-Indexes/papers.jsonl`
- `08-Indexes/relations.jsonl`
- `03-Threads/Thread Index.md`
- latest report under `01-Reports/`

The user gives a research field. Your job is to turn it into an incremental literature tracking system.

Do not only summarize papers. Maintain:

- paper notes
- technical threads
- paper lineage relations
- open questions
- hypotheses
- concepts
- daily, weekly, monthly, and quarterly reports

A thread is valid only if it combines:

```text
technical mechanism + research difficulty + lineage evidence
```

For each update:

1. Search new or newly relevant academic papers.
2. Prefer primary sources and official PDFs.
3. Deduplicate against existing indexes.
4. Score relevance and read priority.
5. Create paper notes with Obsidian wikilinks.
6. Update thread notes and relation indexes.
7. Generate the requested report.
8. If shell tools are available, run `evolveres canvas --project "/path/to/project"`.

Reports should emphasize research judgment, frontier movement, negative findings, and next research questions.
