"""Small document libraries that a test writes."""

import datetime as dt
import json
from pathlib import Path
from typing import Any

from borrowbay.domain import Passage


def entry(document_id: str, **changes: Any) -> dict[str, Any]:
    """An entry of the manifest for a current, approved policy, with changes."""
    return {
        "document_id": document_id,
        "file": f"{document_id}.md",
        "title": f"Rules of {document_id}",
        "source_type": "policy",
        "version": 1,
        "status": "current",
        "approved": True,
        "effective_date": "2026-05-04",
        "scope": "lab",
        "replaces": None,
    } | changes


def write_library(
    folder: Path, *documents: tuple[dict[str, Any], str], **manifest: Any
) -> Path:
    """Write each document and the manifest. A text without a title gets one."""
    folder.mkdir(parents=True, exist_ok=True)
    for item, text in documents:
        title = "" if text.startswith("# ") else f"# {item['title']}\n\n"
        (folder / item["file"]).write_text(title + text, encoding="utf-8")
    content = {"documents": [item for item, _ in documents]} | manifest
    (folder / "manifest.json").write_text(json.dumps(content), encoding="utf-8")
    return folder


def passage(name: str, text: str, **changes: Any) -> Passage:
    values: dict[str, Any] = {
        "passage_id": name,
        "document_id": name.partition("#")[0],
        "source_type": "policy",
        "title": f"Rules of {name}",
        "section": "",
        "version": "1",
        "scope": ("lab",),
        "effective_date": dt.date(2026, 5, 4),
        "text": text,
    }
    return Passage(**values | changes)
