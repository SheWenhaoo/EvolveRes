"""Small text helpers."""

from __future__ import annotations

import re


def slugify(text: str, limit: int = 90) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return (value[:limit].strip("-") or "untitled")


def split_terms(text: str) -> list[str]:
    parts = re.split(r"[,;，；、\n]+", text)
    return [part.strip() for part in parts if part.strip()]
