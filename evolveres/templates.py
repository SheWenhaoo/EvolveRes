"""Markdown templates for EvolveRes projects."""

from __future__ import annotations


GENERIC_THREADS = {
    "problem-mechanism-lineage": {
        "title": "Problem-Mechanism Lineage",
        "mechanism": "Track how concrete technical mechanisms evolve to solve the same research difficulty.",
        "difficulty": "New papers are hard to understand unless they are placed in relation to prior problem definitions and mechanism changes.",
    },
    "representation-and-state": {
        "title": "Representation and State",
        "mechanism": "State representations, latent variables, embeddings, world representations, structured representations.",
        "difficulty": "Most fields depend on what is represented, what is hidden, and what information a model or method preserves.",
    },
    "planning-decision-control": {
        "title": "Planning, Decision, and Control",
        "mechanism": "Planning algorithms, policies, controllers, search, decision rules, optimization loops.",
        "difficulty": "Methods need a way to choose actions, interventions, predictions, experiments, or decisions.",
    },
    "memory-context-and-adaptation": {
        "title": "Memory, Context, and Adaptation",
        "mechanism": "Memory modules, retrieval, long context, online adaptation, continual learning, personalization.",
        "difficulty": "Systems often need historical context, domain adaptation, or accumulated evidence.",
    },
    "data-benchmarks-and-evaluation": {
        "title": "Data, Benchmarks, and Evaluation",
        "mechanism": "Datasets, benchmarks, metrics, protocols, ablations, evaluation gaps.",
        "difficulty": "A field's claims are limited by what it measures and the conditions under which it is tested.",
    },
    "foundation-to-specialization": {
        "title": "Foundation to Specialization",
        "mechanism": "General models, transfer, fine-tuning, post-training, adapters, domain specialization.",
        "difficulty": "General methods often need evidence of reliable transfer to the user's target domain.",
    },
}


def home(project_name: str, field: str) -> str:
    return f"""# {project_name}

Research field:

> {field}

## Quick Links

- [[03-Threads/Thread Index|Thread Index]]
- [[04-Questions/Open Questions|Open Questions]]
- [[05-Hypotheses/Hypothesis Index|Hypothesis Index]]
- [[06-Concepts/Concept Index|Concept Index]]
- [[07-Canvas/Literature Map.canvas|Literature Map]]
- [[07-Canvas/Thread Map.canvas|Thread Map]]

## Reports

- [[01-Reports/Daily]]
- [[01-Reports/Weekly]]
- [[01-Reports/Monthly]]
- [[01-Reports/Quarterly]]

## Operating Principle

This project is a research radar, not a bibliography. Each update should connect new papers to technical threads, lineage relations, open questions, hypotheses, and future research decisions.
"""


def thread_note(slug: str, title: str, mechanism: str, difficulty: str) -> str:
    return f"""---
type: thread
thread_id: {slug}
status: seed
tags:
  - evolveres/thread
---

# {title}

## Technical Mechanism

{mechanism}

## Research Difficulty

{difficulty}

## Core Papers

- 

## Lineage

- Origin:
- Extends:
- Split points:

## Evidence

- 

## Negative Findings

- 

## Open Questions

- 

## Related Hypotheses

- 
"""


TEMPLATES = {
    "Paper Note.md": """---
type: paper
paper_id:
title:
year:
source:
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

# {{title}}

## 3-Line Judgment

-

## Metadata

- Authors:
- Venue / Source:
- URL:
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
- Inspires hypotheses:

## Notes
""",
    "Thread Note.md": """---
type: thread
thread_id:
status: candidate
tags:
  - evolveres/thread
---

# {{thread title}}

## Technical Mechanism

## Research Difficulty

## Core Papers

## Lineage

## Evidence

## Negative Findings

## Open Questions

## Related Hypotheses
""",
    "Question Note.md": """---
type: question
status: open
tags:
  - evolveres/question
---

# {{question}}

## Why It Matters

## Related Threads

## Evidence

## What Would Resolve It
""",
    "Hypothesis Note.md": """---
type: hypothesis
status: candidate
confidence: low
tags:
  - evolveres/hypothesis
---

# {{hypothesis}}

## Claim

## Why It Might Be True

## Evidence

## Counterevidence

## Related Papers

## Next Test
""",
    "Daily Report.md": """# Daily Literature Report - {{date}}

## 3-Minute Read

## New Papers

## Thread Updates

## Questions Raised

## Hypotheses Updated

## Negative Findings / Demotions

## Tomorrow Search Terms
""",
    "Weekly Report.md": """# Weekly Literature Review - {{week}}

## Executive Judgment

## Strongest Papers

## Thread Movement

## Corrected Lineage

## Technical Blockers

## Hypotheses

## Evidence / Counterevidence

## Next Week Search Plan
""",
    "Monthly Report.md": """# Monthly Literature Review - {{month}}

## Field Structure

## Core Paper Ranking Changes

## Thread Health

## Question Backlog

## Hypothesis Changes

## Invest / Observe / Avoid
""",
    "Quarterly Report.md": """# Quarterly Research Strategy - {{quarter}}

## Strategic Map

## Durable Opportunities

## Saturated Directions

## Missing Benchmarks / Evaluation Gaps

## Candidate Project Ideas

## Next-Quarter Reading Plan
""",
}


UNIVERSAL_AGENT_TASK = """# EvolveRes Agent Task

Read `config/evolveres.json` first. Then run the requested literature update.

You must:

1. Use the configured field, seed topics, bridge terms, and existing indexes.
2. Search for new or newly relevant academic papers from primary sources when possible.
3. Download arXiv PDFs when available and allowed.
4. Create/update paper notes in `02-Papers/paper-notes/`.
5. Update `08-Indexes/papers.jsonl` and `08-Indexes/relations.jsonl`.
6. Put papers into concrete technical threads. A thread must be a mechanism plus a research difficulty plus evidence, not a vague topic label.
7. Update questions, hypotheses, concept notes, and Obsidian canvas maps.
8. Write the cadence report requested by the user.

Prefer research judgment over paper volume. Every important claim should cite specific paper notes with wikilinks.
"""
