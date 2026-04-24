"""Field parsing helpers for bootstrapping an EvolveRes project."""

from __future__ import annotations

import json

from .slug import slugify, split_terms


DEFAULT_BRIDGE_TERMS = [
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


def parse_field(field: str, seed_topics: list[str] | None = None) -> dict:
    terms = split_terms(field)
    seeds = seed_topics or terms[:8] or [field]
    candidate_threads = []
    for term in seeds[:6]:
        slug = slugify(term)
        candidate_threads.append(
            {
                "slug": slug,
                "title": term,
                "status": "candidate",
                "instruction": "Keep only if initial literature evidence shows a concrete mechanism, research difficulty, and lineage.",
            }
        )
    return {
        "field": field,
        "seed_topics": seeds,
        "bridge_terms": DEFAULT_BRIDGE_TERMS,
        "candidate_threads": candidate_threads,
        "first_run_questions": [
            "What are the core research objects and tasks?",
            "Which technical mechanisms recur across recent papers?",
            "Which papers define the main lineage rather than only applying known methods?",
            "Which benchmarks, datasets, or evaluation protocols shape the field?",
            "Which directions look popular but weakly connected to the user's target problem?",
        ],
        "agent_instruction": "Use this parsed field only as a starting point. Replace vague threads with evidence-backed mechanism threads after reading the first paper set.",
    }


def parse_field_json(field: str, seed_topics: list[str] | None = None) -> str:
    return json.dumps(parse_field(field, seed_topics), ensure_ascii=False, indent=2) + "\n"
