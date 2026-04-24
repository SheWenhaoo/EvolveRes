"""Project initialization and report scaffolding."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from .slug import slugify, split_terms
from .templates import GENERIC_THREADS, TEMPLATES, UNIVERSAL_AGENT_TASK, home, thread_note


PROJECT_DIRS = [
    "01-Reports/Daily",
    "01-Reports/Weekly",
    "01-Reports/Monthly",
    "01-Reports/Quarterly",
    "02-Papers/_PDFs",
    "02-Papers/paper-notes",
    "03-Threads",
    "04-Questions",
    "05-Hypotheses",
    "06-Concepts",
    "07-Canvas",
    "08-Indexes",
    "99-Templates",
    "config",
    "agent-prompts",
]


CADENCE = {
    "daily": ("01-Reports/Daily", "Daily Report.md"),
    "weekly": ("01-Reports/Weekly", "Weekly Report.md"),
    "monthly": ("01-Reports/Monthly", "Monthly Report.md"),
    "quarterly": ("01-Reports/Quarterly", "Quarterly Report.md"),
}


def write_if_missing(path: Path, content: str, overwrite: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        return
    path.write_text(content, encoding="utf-8")


def empty_canvas() -> str:
    return json.dumps({"nodes": [], "edges": []}, ensure_ascii=False, indent=2) + "\n"


def build_config(project_name: str, field: str, seed_topics: list[str]) -> dict:
    parsed_terms = split_terms(field)
    seeds = seed_topics or parsed_terms[:8] or [field]
    bridge_terms = [
        "survey",
        "benchmark",
        "state of the art",
        "foundation model",
        "memory",
        "planning",
        "representation learning",
        "evaluation",
        "open problems",
    ]
    return {
        "project": {
            "name": project_name,
            "field": field,
            "language": "zh-CN",
            "link_style": "wikilink",
        },
        "cadence": {
            "daily": True,
            "weekly": True,
            "monthly": True,
            "quarterly": True,
        },
        "search": {
            "first_run_years": 10,
            "routine_recent_days": 3,
            "weekly_recent_days": 30,
            "monthly_recent_days": 120,
            "seed_topics": seeds,
            "bridge_terms": bridge_terms,
        },
        "scoring": {
            "scale": "0-5",
            "fields": [
                "domain_relevance",
                "method_relevance",
                "frontier_value",
                "lineage_value",
                "read_priority",
            ],
        },
        "threads": list(GENERIC_THREADS.keys()),
        "agent": {
            "first_run_instruction": "Parse the field into concrete technical threads only after reading initial literature evidence.",
            "daily_instruction": "Prioritize incremental frontier tracking and research judgment.",
            "weekly_instruction": "Run broader recalibration and correct drift.",
            "monthly_instruction": "Summarize field structure and re-rank core papers.",
            "quarterly_instruction": "Generate strategic research directions.",
        },
    }


def init_project(
    project: Path,
    field: str,
    project_name: str | None = None,
    seed_topics: list[str] | None = None,
    overwrite: bool = False,
) -> Path:
    root = project.expanduser().resolve()
    name = project_name or root.name or "evolveres-project"
    root.mkdir(parents=True, exist_ok=True)
    for directory in PROJECT_DIRS:
        (root / directory).mkdir(parents=True, exist_ok=True)

    config = build_config(name, field, seed_topics or [])
    write_if_missing(root / "config/evolveres.json", json.dumps(config, ensure_ascii=False, indent=2) + "\n", overwrite)
    write_if_missing(root / "00-Home.md", home(name, field), overwrite)
    write_if_missing(root / "04-Questions/Open Questions.md", "# Open Questions\n\n", False)
    write_if_missing(root / "05-Hypotheses/Hypothesis Index.md", "# Hypothesis Index\n\n", False)
    write_if_missing(root / "06-Concepts/Concept Index.md", "# Concept Index\n\n", False)
    write_if_missing(root / "07-Canvas/Literature Map.canvas", empty_canvas(), False)
    write_if_missing(root / "07-Canvas/Thread Map.canvas", empty_canvas(), False)
    write_if_missing(root / "08-Indexes/papers.jsonl", "", False)
    write_if_missing(root / "08-Indexes/relations.jsonl", "", False)
    write_if_missing(root / "08-Indexes/runs.jsonl", "", False)
    write_if_missing(root / "agent-prompts/evolveres-task.md", UNIVERSAL_AGENT_TASK, overwrite)

    index_lines = ["# Thread Index", ""]
    for slug, item in GENERIC_THREADS.items():
        write_if_missing(
            root / f"03-Threads/{slug}.md",
            thread_note(slug, item["title"], item["mechanism"], item["difficulty"]),
            overwrite,
        )
        index_lines.append(f"- [[{slug}|{item['title']}]]")
    write_if_missing(root / "03-Threads/Thread Index.md", "\n".join(index_lines) + "\n", overwrite)

    for name, content in TEMPLATES.items():
        write_if_missing(root / "99-Templates" / name, content, overwrite)
    return root


def quarter(date: dt.date) -> str:
    return f"{date.year}-Q{((date.month - 1) // 3) + 1}"


def render_template(template: str, date: dt.date) -> str:
    iso = date.isoformat()
    week = f"{date.isocalendar().year}-W{date.isocalendar().week:02d}"
    month = f"{date.year}-{date.month:02d}"
    return (
        template.replace("{{date}}", iso)
        .replace("{{week}}", week)
        .replace("{{month}}", month)
        .replace("{{quarter}}", quarter(date))
    )


def report_name(cadence: str, date: dt.date) -> str:
    if cadence == "daily":
        return f"{date.isoformat()}-daily_report.md"
    if cadence == "weekly":
        return f"{date.isocalendar().year}-W{date.isocalendar().week:02d}-weekly_review.md"
    if cadence == "monthly":
        return f"{date.year}-{date.month:02d}-monthly_review.md"
    return f"{quarter(date)}-quarterly_strategy.md"


def scaffold_report(project: Path, cadence: str, date: dt.date, overwrite: bool = False) -> Path:
    root = project.expanduser().resolve()
    out_dir, template_name = CADENCE[cadence]
    template = (root / "99-Templates" / template_name).read_text(encoding="utf-8")
    out_path = root / out_dir / report_name(cadence, date)
    if out_path.exists() and not overwrite:
        return out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_template(template, date), encoding="utf-8")
    return out_path


def add_paper_note(
    project: Path,
    title: str,
    year: int | None = None,
    source: str = "",
    url: str = "",
    threads: list[str] | None = None,
    overwrite: bool = False,
) -> Path:
    root = project.expanduser().resolve()
    paper_id = slugify(title)
    note_path = root / "02-Papers/paper-notes" / f"{paper_id}.md"
    thread_links = "\n".join(f"  - [[{thread}]]" for thread in (threads or []))
    content = f"""---
type: paper
paper_id: {paper_id}
title: "{title}"
year: {year or ""}
source: "{source}"
status: new
tags:
  - evolveres/paper
scores:
  domain_relevance: 0
  method_relevance: 0
  frontier_value: 0
  lineage_value: 0
  read_priority: 0
---

# {title}

## 3-Line Judgment

-

## Metadata

- Authors:
- Venue / Source: {source}
- URL: {url}
- PDF:

## Problem

## Technical Mechanism

## Evidence

## Limitations

## Relation To My Field

## Relations

- Extends:
- Uses method from:
- Solves limitation of:
- Contrasts with:
- Belongs to threads:
{thread_links}
- Inspires hypotheses:

## Notes
"""
    write_if_missing(note_path, content, overwrite)
    index_row = {
        "id": paper_id,
        "title": title,
        "year": year,
        "source": source,
        "url": url,
        "note_path": f"02-Papers/paper-notes/{paper_id}.md",
        "status": "new",
        "threads": threads or [],
        "added": dt.date.today().isoformat(),
        "updated": dt.date.today().isoformat(),
    }
    papers_index = root / "08-Indexes/papers.jsonl"
    existing = papers_index.read_text(encoding="utf-8") if papers_index.exists() else ""
    if paper_id not in existing:
        papers_index.write_text(existing + json.dumps(index_row, ensure_ascii=False) + "\n", encoding="utf-8")
    relations_index = root / "08-Indexes/relations.jsonl"
    existing_relations = relations_index.read_text(encoding="utf-8") if relations_index.exists() else ""
    for thread in threads or []:
        relation_key = f"{paper_id}|belongs-to-thread|{thread}"
        if relation_key in existing_relations:
            continue
        relation = {
            "id": relation_key,
            "from": f"02-Papers/paper-notes/{paper_id}.md",
            "to": f"03-Threads/{thread}.md",
            "relation": "belongs-to-thread",
            "confidence": 0.5,
            "evidence": "Created from CLI thread assignment; verify during the next literature update.",
            "added": dt.date.today().isoformat(),
        }
        existing_relations += json.dumps(relation, ensure_ascii=False) + "\n"
    relations_index.write_text(existing_relations, encoding="utf-8")
    return note_path
