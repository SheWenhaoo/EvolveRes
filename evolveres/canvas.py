"""Obsidian canvas generation."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def node_id(path: str) -> str:
    return hashlib.sha1(path.encode("utf-8")).hexdigest()[:12]


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def relative(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def collect_files(root: Path) -> dict[str, list[str]]:
    groups = {"threads": [], "papers": [], "hypotheses": [], "questions": []}
    thread_dir = root / "03-Threads"
    paper_dir = root / "02-Papers/paper-notes"
    hyp_dir = root / "05-Hypotheses"
    question_dir = root / "04-Questions"
    if thread_dir.exists():
        groups["threads"] = [relative(root, p) for p in sorted(thread_dir.glob("*.md")) if p.name != "Thread Index.md"]
    if paper_dir.exists():
        groups["papers"] = [relative(root, p) for p in sorted(paper_dir.glob("*.md"))]
    if hyp_dir.exists():
        groups["hypotheses"] = [relative(root, p) for p in sorted(hyp_dir.glob("*.md")) if p.name != "Hypothesis Index.md"]
    if question_dir.exists():
        groups["questions"] = [relative(root, p) for p in sorted(question_dir.glob("*.md")) if p.name != "Open Questions.md"]
    return groups


def make_nodes(groups: dict[str, list[str]]) -> list[dict]:
    layout = {
        "threads": (0, 0),
        "papers": (520, 0),
        "hypotheses": (1040, 0),
        "questions": (1040, 360),
    }
    nodes: list[dict] = []
    for group, files in groups.items():
        x, y0 = layout[group]
        for idx, file in enumerate(files):
            nodes.append(
                {
                    "id": node_id(file),
                    "type": "file",
                    "file": file,
                    "x": x,
                    "y": y0 + idx * 180,
                    "width": 400,
                    "height": 120,
                }
            )
    return nodes


def make_edges(relations: list[dict], known_files: set[str]) -> list[dict]:
    edges: list[dict] = []
    for idx, row in enumerate(relations):
        src = row.get("from")
        dst = row.get("to")
        if src not in known_files or dst not in known_files:
            continue
        edges.append(
            {
                "id": f"edge-{idx:05d}",
                "fromNode": node_id(src),
                "fromSide": "right",
                "toNode": node_id(dst),
                "toSide": "left",
                "label": row.get("relation", "relates"),
            }
        )
    return edges


def write_canvas(path: Path, nodes: list[dict], edges: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_canvas(project: Path) -> tuple[Path, Path]:
    root = project.expanduser().resolve()
    groups = collect_files(root)
    nodes = make_nodes(groups)
    known = {node["file"] for node in nodes}
    relations = read_jsonl(root / "08-Indexes/relations.jsonl")
    edges = make_edges(relations, known)
    literature = root / "07-Canvas/Literature Map.canvas"
    thread_map = root / "07-Canvas/Thread Map.canvas"
    write_canvas(literature, nodes, edges)

    thread_files = {n["file"] for n in nodes if n["file"].startswith("03-Threads/")}
    thread_edges = make_edges(
        [r for r in relations if r.get("from") in thread_files or r.get("to") in thread_files],
        known,
    )
    write_canvas(thread_map, nodes, thread_edges)
    return literature, thread_map
