"""Minimal arXiv API helper."""

from __future__ import annotations

import datetime as dt
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from .slug import slugify


ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"


def arxiv_id(entry_id: str) -> str:
    return entry_id.rstrip("/").split("/")[-1]


def build_query(query: str, days: int | None) -> str:
    if not days:
        return query
    end = dt.datetime.utcnow()
    start = end - dt.timedelta(days=days)
    return f"({query}) AND submittedDate:[{start:%Y%m%d%H%M} TO {end:%Y%m%d%H%M}]"


def search_arxiv(query: str, max_results: int = 25, days: int | None = None) -> list[dict]:
    params = urllib.parse.urlencode(
        {
            "search_query": build_query(query, days),
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read()
    root = ET.fromstring(data)
    papers: list[dict] = []
    for entry in root.findall(f"{ATOM}entry"):
        entry_id = entry.findtext(f"{ATOM}id", default="")
        primary_category = entry.find(f"{ARXIV}primary_category")
        pdf_url = ""
        for link in entry.findall(f"{ATOM}link"):
            if link.attrib.get("title") == "pdf":
                pdf_url = link.attrib.get("href", "")
        papers.append(
            {
                "id": f"arxiv-{arxiv_id(entry_id)}",
                "arxiv_id": arxiv_id(entry_id),
                "title": " ".join(entry.findtext(f"{ATOM}title", default="").split()),
                "summary": " ".join(entry.findtext(f"{ATOM}summary", default="").split()),
                "authors": [author.findtext(f"{ATOM}name", default="") for author in entry.findall(f"{ATOM}author")],
                "published": entry.findtext(f"{ATOM}published", default=""),
                "updated": entry.findtext(f"{ATOM}updated", default=""),
                "primary_category": primary_category.attrib.get("term", "") if primary_category is not None else "",
                "url": entry_id,
                "pdf_url": pdf_url,
            }
        )
    return papers


def download_pdf(paper: dict, target: Path) -> str:
    folder = target / f"{paper['id']}-{slugify(paper['title'])}"
    folder.mkdir(parents=True, exist_ok=True)
    pdf_path = folder / "paper.pdf"
    if not pdf_path.exists() and paper.get("pdf_url"):
        with urllib.request.urlopen(paper["pdf_url"], timeout=60) as response:
            pdf_path.write_bytes(response.read())
        time.sleep(1)
    (folder / "metadata.json").write_text(json.dumps(paper, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return pdf_path.as_posix()


def write_jsonl(rows: list[dict], output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + ("\n" if rows else ""), encoding="utf-8")
    return output
