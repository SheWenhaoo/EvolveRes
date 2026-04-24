"""Project health checks."""

from __future__ import annotations

import json
from pathlib import Path


REQUIRED_DIRS = [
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
]


REQUIRED_FILES = [
    "00-Home.md",
    "config/evolveres.json",
    "03-Threads/Thread Index.md",
    "04-Questions/Open Questions.md",
    "05-Hypotheses/Hypothesis Index.md",
    "06-Concepts/Concept Index.md",
    "07-Canvas/Literature Map.canvas",
    "07-Canvas/Thread Map.canvas",
    "08-Indexes/papers.jsonl",
    "08-Indexes/relations.jsonl",
    "08-Indexes/runs.jsonl",
    "99-Templates/Paper Note.md",
    "99-Templates/Daily Report.md",
    "99-Templates/Weekly Report.md",
    "99-Templates/Monthly Report.md",
    "99-Templates/Quarterly Report.md",
]


def check_jsonl(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.exists():
        return errors
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}:{lineno}: invalid JSONL ({exc.msg})")
    return errors


def doctor(project: Path) -> dict:
    root = project.expanduser().resolve()
    missing_dirs = [item for item in REQUIRED_DIRS if not (root / item).is_dir()]
    missing_files = [item for item in REQUIRED_FILES if not (root / item).is_file()]
    jsonl_errors = []
    for name in ["papers.jsonl", "relations.jsonl", "runs.jsonl"]:
        jsonl_errors.extend(check_jsonl(root / "08-Indexes" / name))
    ok = not missing_dirs and not missing_files and not jsonl_errors
    return {
        "project": root.as_posix(),
        "ok": ok,
        "missing_dirs": missing_dirs,
        "missing_files": missing_files,
        "jsonl_errors": jsonl_errors,
    }


def format_doctor(result: dict) -> str:
    lines = [f"Project: {result['project']}"]
    lines.append(f"Status: {'ok' if result['ok'] else 'needs attention'}")
    if result["missing_dirs"]:
        lines.append("Missing directories:")
        lines.extend(f"- {item}" for item in result["missing_dirs"])
    if result["missing_files"]:
        lines.append("Missing files:")
        lines.extend(f"- {item}" for item in result["missing_files"])
    if result["jsonl_errors"]:
        lines.append("JSONL errors:")
        lines.extend(f"- {item}" for item in result["jsonl_errors"])
    return "\n".join(lines) + "\n"
