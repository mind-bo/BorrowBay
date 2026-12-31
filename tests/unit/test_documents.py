import datetime as dt
import json
from pathlib import Path

import pytest

from borrowbay.documents.store import approved_documents
from borrowbay.domain import Passage


@pytest.mark.task("BR-16")
def test_only_approved_documents_are_given_out(tmp_path: Path) -> None:
    def document(document_id: str, approved: bool) -> dict[str, object]:
        return {
            "document_id": document_id,
            "source_type": "policy",
            "title": f"Title of {document_id}",
            "approved": approved,
            "text": f"Text of {document_id}.",
            "approval": "invented",
        }

    path = tmp_path / "documents.json"
    documents = [document("Q8", True), document("Q7", False), document("Q3", True)]
    path.write_text(json.dumps({"status": "invented", "documents": documents}))

    assert [(item.passage_id, item.text) for item in approved_documents(path)] == [
        ("Q8", "Text of Q8."),
        ("Q3", "Text of Q3."),
    ]


@pytest.mark.task("BR-16")
def test_documents_of_the_product() -> None:
    documents = approved_documents()

    assert [
        (item.passage_id, item.source_type, item.title, item.scope)
        for item in documents
    ] == [
        ("P1", "policy", "Cancellation policy", ("lab",)),
        ("P2", "policy", "Booking policy", ("lab",)),
        ("P3", "policy", "Camera collection", ("CAM-01",)),
        ("M1", "manual", "Equipment manual", ("CAM-01",)),
    ]
    assert documents[2] == Passage(
        passage_id="P3",
        document_id="P3",
        source_type="policy",
        title="Camera collection",
        section="",
        version="1",
        scope=("CAM-01",),
        effective_date=dt.date(2026, 12, 24),
        text="Collect the thermal camera at the front desk. Bring your lab badge.",
    )
