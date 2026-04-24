"""EvolveRes command line interface."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

from .arxiv import download_pdf, search_arxiv, write_jsonl
from .canvas import update_canvas
from .doctor import doctor, format_doctor
from .field import parse_field_json
from .prompts import PROMPTS
from .project import add_paper_note, init_project, scaffold_report


def parse_date(value: str | None) -> dt.date:
    return dt.date.fromisoformat(value) if value else dt.date.today()


def cmd_init(args: argparse.Namespace) -> int:
    root = init_project(
        Path(args.project),
        field=args.field,
        project_name=args.name,
        seed_topics=args.seed_topic,
        overwrite=args.overwrite,
    )
    print(root)
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    path = scaffold_report(Path(args.project), args.cadence, parse_date(args.date), overwrite=args.overwrite)
    print(path)
    return 0


def cmd_canvas(args: argparse.Namespace) -> int:
    literature, thread_map = update_canvas(Path(args.project))
    print(literature)
    print(thread_map)
    return 0


def cmd_arxiv(args: argparse.Namespace) -> int:
    rows = search_arxiv(args.query, max_results=args.max_results, days=args.days)
    if args.download_dir:
        target = Path(args.download_dir).expanduser().resolve()
        for row in rows:
            row["pdf_path"] = download_pdf(row, target)
    if args.output:
        print(write_jsonl(rows, Path(args.output).expanduser().resolve()))
    else:
        print("\n".join(json.dumps(row, ensure_ascii=False) for row in rows))
    return 0


def cmd_add_paper(args: argparse.Namespace) -> int:
    note = add_paper_note(
        Path(args.project),
        title=args.title,
        year=args.year,
        source=args.source or "",
        url=args.url or "",
        threads=args.thread,
        overwrite=args.overwrite,
    )
    print(note)
    return 0


def cmd_field(args: argparse.Namespace) -> int:
    text = parse_field_json(args.field, args.seed_topic)
    if args.output:
        path = Path(args.output).expanduser().resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(path)
    else:
        print(text, end="")
    return 0


def cmd_prompt(args: argparse.Namespace) -> int:
    print(PROMPTS[args.target])
    return 0


def cmd_doctor(args: argparse.Namespace) -> int:
    result = doctor(Path(args.project))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_doctor(result), end="")
    return 0 if result["ok"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="evolveres")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize an EvolveRes project")
    p_init.add_argument("--project", required=True, help="Target project directory")
    p_init.add_argument("--field", required=True, help="User's research field and constraints")
    p_init.add_argument("--name", help="Project name; defaults to directory name")
    p_init.add_argument("--seed-topic", action="append", default=[], help="Optional search seed; can be repeated")
    p_init.add_argument("--overwrite", action="store_true")
    p_init.set_defaults(func=cmd_init)

    p_report = sub.add_parser("report", help="Create a report scaffold")
    p_report.add_argument("--project", required=True)
    p_report.add_argument("--cadence", choices=["daily", "weekly", "monthly", "quarterly"], required=True)
    p_report.add_argument("--date", help="YYYY-MM-DD; defaults to today")
    p_report.add_argument("--overwrite", action="store_true")
    p_report.set_defaults(func=cmd_report)

    p_canvas = sub.add_parser("canvas", help="Refresh Obsidian canvas files")
    p_canvas.add_argument("--project", required=True)
    p_canvas.set_defaults(func=cmd_canvas)

    p_arxiv = sub.add_parser("arxiv", help="Search arXiv and optionally download PDFs")
    p_arxiv.add_argument("--query", required=True)
    p_arxiv.add_argument("--days", type=int)
    p_arxiv.add_argument("--max-results", type=int, default=25)
    p_arxiv.add_argument("--output")
    p_arxiv.add_argument("--download-dir")
    p_arxiv.set_defaults(func=cmd_arxiv)

    p_add = sub.add_parser("add-paper", help="Create a paper note and append the paper index")
    p_add.add_argument("--project", required=True)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--year", type=int)
    p_add.add_argument("--source")
    p_add.add_argument("--url")
    p_add.add_argument("--thread", action="append", default=[])
    p_add.add_argument("--overwrite", action="store_true")
    p_add.set_defaults(func=cmd_add_paper)

    p_field = sub.add_parser("field", help="Parse a field description into starter search inputs")
    p_field.add_argument("--field", required=True)
    p_field.add_argument("--seed-topic", action="append", default=[], help="Optional search seed; can be repeated")
    p_field.add_argument("--output")
    p_field.set_defaults(func=cmd_field)

    p_prompt = sub.add_parser("prompt", help="Print an agent prompt")
    p_prompt.add_argument("--target", choices=sorted(PROMPTS.keys()), default="universal")
    p_prompt.set_defaults(func=cmd_prompt)

    p_doctor = sub.add_parser("doctor", help="Check an EvolveRes project")
    p_doctor.add_argument("--project", required=True)
    p_doctor.add_argument("--json", action="store_true")
    p_doctor.set_defaults(func=cmd_doctor)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
