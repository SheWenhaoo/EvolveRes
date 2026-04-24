# EvolveRes

EvolveRes is a lightweight academic research radar for incremental literature tracking, paper summarization, and frontier monitoring.

It creates a Markdown/Obsidian-compatible project workspace, keeps paper notes and indexes, builds research-thread maps, and gives Codex, Claude, or OpenClaw a shared prompt contract for daily, weekly, monthly, and quarterly literature reports.

## What It Does

- Initializes a structured academic project from a user-provided research field.
- Maintains paper notes, report files, hypotheses, questions, concepts, and JSONL indexes.
- Supports Obsidian wikilinks and `.canvas` maps for paper/thread lineage.
- Provides one universal agent prompt plus Codex, Claude, and OpenClaw adapters.
- Includes a small Python CLI with no required third-party dependencies.

## Quick Start

```bash
git clone <your-repo-url> EvolveRes
cd EvolveRes
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Preview how EvolveRes parses your field:

```bash
evolveres field \
  --field "large language model reasoning, test-time scaling, verifier-guided search, process supervision"
```

Create a new research project:

```bash
evolveres init \
  --project "/path/to/your/Obsidian Vault/research-project" \
  --field "your academic field, research topic, and constraints"
```

Create today's report scaffold:

```bash
evolveres report --project "/path/to/your/Obsidian Vault/research-project" --cadence daily
```

Refresh Obsidian canvas maps:

```bash
evolveres canvas --project "/path/to/your/Obsidian Vault/research-project"
```

Check project health:

```bash
evolveres doctor --project "/path/to/your/Obsidian Vault/research-project"
```

## Use With An Agent

Give your agent the universal prompt:

- `prompts/universal-agent.md`
- Codex skill: `prompts/codex-skill/SKILL.md`
- Claude project instructions: `prompts/claude/project-instructions.md`
- OpenClaw agent prompt: `prompts/openclaw/agent.md`

You can also print prompts from the CLI:

```bash
evolveres prompt --target codex
evolveres prompt --target claude
evolveres prompt --target openclaw
```

Then ask:

```text
Use EvolveRes on /path/to/my/research-project.
Run today's incremental literature update, download arXiv PDFs when available, update paper notes, update research threads, refresh canvas maps, and write the daily report.
```

## Project Layout Created By `init`

```text
research-project/
├── 00-Home.md
├── 01-Reports/
│   ├── Daily/
│   ├── Weekly/
│   ├── Monthly/
│   └── Quarterly/
├── 02-Papers/
│   ├── _PDFs/
│   └── paper-notes/
├── 03-Threads/
├── 04-Questions/
├── 05-Hypotheses/
├── 06-Concepts/
├── 07-Canvas/
├── 08-Indexes/
├── 99-Templates/
└── config/evolveres.json
```

## Research Philosophy

EvolveRes is not a paper list generator. Each update should answer:

- What changed in the field?
- Which papers are actually worth reading?
- Which technical thread does each paper belong to?
- What relation does a new paper have to previous work?
- What hypotheses became stronger, weaker, or obsolete?
- What should the researcher read or test next?

## Core Cadences

- Daily: incremental new papers and short frontier scan.
- Weekly: broader recalibration to reduce drift.
- Monthly: structural field summary and core-paper re-ranking.
- Quarterly: strategic research map and future project directions.

## Manual arXiv Search

The CLI includes a simple arXiv API helper:

```bash
evolveres arxiv \
  --query "large language model reasoning test time scaling" \
  --days 7 \
  --max-results 20 \
  --output ./arxiv-results.jsonl
```

To download PDFs:

```bash
evolveres arxiv \
  --query "process supervision verifier large language models" \
  --days 30 \
  --download-dir "/path/to/research-project/02-Papers/_PDFs"
```

No package install is required if you run from the repository:

```bash
python3 -m evolveres init --project "/path/to/project" --field "your field"
```

## License

MIT
