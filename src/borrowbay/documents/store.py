"""The short documents. Only approved ones leave this module (C-13)."""

import datetime as dt
import json
from pathlib import Path

from borrowbay.domain import Passage

DOCUMENTS = Path(__file__).parents[1] / "content" / "documents.json"
_VERSION = "1"
_EFFECTIVE_DATE = dt.date(2026, 12, 24)
_WHOLE_LAB = ("lab",)
_SCOPES = {"P3": ("CAM-01",), "M1": ("CAM-01",)}


def approved_documents(path: Path = DOCUMENTS) -> tuple[Passage, ...]:
    documents = json.loads(path.read_text(encoding="utf-8"))["documents"]
    return tuple(
        Passage(
            passage_id=document["document_id"],
            document_id=document["document_id"],
            source_type=document["source_type"],
            title=document["title"],
            section="",
            version=_VERSION,
            scope=_SCOPES.get(document["document_id"], _WHOLE_LAB),
            effective_date=_EFFECTIVE_DATE,
            text=document["text"],
        )
        for document in documents
        if document["approved"] is True
    )
