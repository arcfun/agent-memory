from __future__ import annotations

import json
import re
from typing import Any


FRONT_MATTER_BOUNDARY = "---"


def tokenize(text: str) -> list[str]:
    return re.findall(r"[\w\u4e00-\u9fff]+", text.lower())


def dump_front_matter(metadata: dict[str, Any], body: str) -> str:
    return (
        f"{FRONT_MATTER_BOUNDARY}\n"
        f"{json.dumps(metadata, ensure_ascii=False, indent=2, sort_keys=True)}\n"
        f"{FRONT_MATTER_BOUNDARY}\n\n"
        f"{body.rstrip()}\n"
    )


def load_front_matter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith(FRONT_MATTER_BOUNDARY):
        return {}, text
    parts = text.split(FRONT_MATTER_BOUNDARY, 2)
    if len(parts) < 3:
        return {}, text
    metadata = json.loads(parts[1])
    return metadata, parts[2].lstrip()


def snippet(text: str, query: str, size: int = 220) -> str:
    q_terms = tokenize(query)
    lower = text.lower()
    positions = [lower.find(term) for term in q_terms if lower.find(term) >= 0]
    start = max(0, min(positions) - 40) if positions else 0
    end = min(len(text), start + size)
    return text[start:end].replace("\n", " ").strip()

