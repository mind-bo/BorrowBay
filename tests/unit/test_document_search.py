import datetime as dt

import pytest

from borrowbay.documents.search import DocumentSearch
from borrowbay.documents.store import approved_documents
from borrowbay.domain import EquipmentId, Instrument, Passage

CAMERA = Instrument(EquipmentId("CAM-01"), "Thermal camera")
LOAD = Instrument(EquipmentId("ELD-01"), "Electronic load")


def found(
    texts: dict[str, str], message: str, equipment: Instrument | None = None
) -> list[str]:
    """The IDs of the documents that the search gives, best first."""
    documents = [
        Passage(
            passage_id=document_id,
            document_id=document_id,
            source_type="policy",
            title="Zebra",
            section="",
            version="1",
            scope=("lab",),
            effective_date=dt.date(2026, 5, 4),
            text=text,
        )
        for document_id, text in texts.items()
    ]
    result = DocumentSearch(documents).search(message, equipment)
    return [passage.document_id for passage in result.passages]


def matches(text: str, message: str) -> bool:
    return found({"D1": text}, message) == ["D1"]


@pytest.mark.task("BR-45")
def test_document_needs_a_shared_term() -> None:
    texts = {"D1": "Wear goggles.", "D2": "Wear gloves.", "D3": "Lock the door."}

    assert found(texts, "Which gloves?") == ["D2"]
    assert found(texts, "Any umbrella?") == []


@pytest.mark.task("BR-45")
def test_title_is_not_searched() -> None:
    assert not matches("Wear goggles.", "zebra")


@pytest.mark.task("BR-45")
@pytest.mark.parametrize("message", ["What is it?", "", "?!", "Is this for you?"])
def test_message_with_stop_words_only_finds_nothing(message: str) -> None:
    assert not matches("What is this? It is for you.", message)


@pytest.mark.task("BR-45")
def test_at_most_four_documents() -> None:
    texts = {f"D{number}": "Gloves" for number in range(1, 7)}

    assert found(texts, "gloves") == ["D1", "D2", "D3", "D4"]


@pytest.mark.task("BR-45")
def test_equal_scores_are_in_the_order_of_the_ids() -> None:
    texts = {"P9": "Gloves and boots", "M7": "Boots and gloves", "P10": "Gloves, boots"}

    assert found(texts, "gloves, boots") == ["M7", "P10", "P9"]


@pytest.mark.task("BR-45")
def test_rare_term_counts_more() -> None:
    texts = {"D1": "gloves", "D2": "gloves", "D3": "boots"}

    assert found(texts, "gloves boots") == ["D3", "D1", "D2"]


@pytest.mark.task("BR-45")
def test_sum_of_the_terms_gives_the_rank() -> None:
    # N is 3. D3 has ln(1 + 3/2) + ln(1 + 3/2) = 1.83, D1 has ln(1 + 3/1) = 1.39.
    texts = {"D1": "boots", "D2": "gloves mask", "D3": "gloves mask"}

    assert found(texts, "boots gloves mask") == ["D2", "D3", "D1"]


@pytest.mark.task("BR-45")
def test_repeated_term_counts_one_time() -> None:
    texts = {"D1": "boots", "D2": "gloves gloves gloves"}

    assert found(texts, "gloves gloves boots") == ["D1", "D2"]


@pytest.mark.task("BR-45")
@pytest.mark.parametrize("term", ["thermal", "CHAMBERS", "psu-01"])
def test_term_of_an_instrument_counts_half(term: str) -> None:
    # The names of the instrument that an ID adds are in no document.
    texts = {"D1": term, "D2": "gloves"}

    assert found(texts, f"{term} gloves") == ["D2", "D1"]


@pytest.mark.task("BR-45")
def test_two_halves_equal_one_term() -> None:
    texts = {"D1": "thermal camera", "D2": "gloves", "D3": "thermal"}

    # N is 3: D1 has (ln 2.5 + ln 4) / 2 = 1.15, D2 has ln 4 = 1.39.
    assert found(texts, "thermal camera gloves") == ["D2", "D1", "D3"]
    assert found({"D1": "thermal camera", "D2": "gloves"}, "camera gloves thermal") == [
        "D1",
        "D2",
    ]


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    ("word", "same"),
    [
        pytest.param("calibrations", "calibr", id="ations"),
        pytest.param("calibration", "calibr", id="ation"),
        pytest.param("directions", "direct", id="ions"),
        pytest.param("direction", "direct", id="ion"),
        pytest.param("bookings", "book", id="ings"),
        pytest.param("testing", "test", id="ing"),
        pytest.param("batteries", "batter", id="ies"),
        pytest.param("tested", "test", id="ed"),
        pytest.param("boxes", "box", id="es"),
        pytest.param("gloves", "glov", id="es before s"),
        pytest.param("boots", "boot", id="s"),
        pytest.param("battery", "batter", id="y"),
        pytest.param("cable", "cabl", id="e"),
        pytest.param("stations", "stat", id="ions after ations leaves two letters"),
        pytest.param("rations", "rat", id="ions after ations leaves one"),
        pytest.param("bed", "bed", id="ed leaves one letter"),
        pytest.param("cancellation", "cancel", id="double letter after an ending"),
        pytest.param("mitt", "mit", id="double letter without an ending"),
        pytest.param("egging", "egg", id="three letters keep a double letter"),
    ],
)
def test_word_is_reduced(word: str, same: str) -> None:
    assert matches(word, same.upper())
    assert matches(same, word)


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    ("text", "message"),
    [
        pytest.param("bed", "b", id="ending leaves one letter"),
        pytest.param("king", "k", id="ing leaves one letter"),
        pytest.param("egg", "eg", id="double letter in a short word"),
        pytest.param("mitten", "mit", id="only the last letter"),
        pytest.param("2nds", "2nd", id="word with a digit"),
        pytest.param("cam-01", "cam", id="part of an ID"),
        pytest.param("cam-01", "01", id="number of an ID"),
    ],
)
def test_word_is_not_reduced(text: str, message: str) -> None:
    assert not matches(text, message)


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("Collect the parcel", "pickup"),
        ("Collection", "Where do I pick a parcel?"),
        ("Bookings", "reserve"),
        ("Book", "reservations"),
        ("two hours", "How long?"),
        ("hour", "limits"),
        ("hourly hours", "duration"),
    ],
)
def test_words_with_the_same_meaning(text: str, message: str) -> None:
    assert matches(text, message)
    assert matches(message, text)


@pytest.mark.task("BR-45")
def test_words_are_split_at_other_characters() -> None:
    assert matches("a USB-C cable/adapter", "usb")
    assert matches("a USB-C cable/adapter", "Adapters?")


@pytest.mark.task("BR-45")
def test_instrument_is_added_if_the_message_names_none() -> None:
    texts = {"D1": "The thermal camera is fragile.", "D2": "Gloves"}

    assert found(texts, "Can I drop it?") == []
    assert found(texts, "Can I drop it?", CAMERA) == ["D1"]


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    "message",
    ["Can the ELECTRONIC LOAD drop?", "Can eld-01 drop?", "Electronic\n load drop?"],
)
def test_named_instrument_is_not_replaced(message: str) -> None:
    texts = {"D1": "The thermal camera is fragile.", "D2": "An electronic load"}

    assert found(texts, message, CAMERA) == ["D2"]


@pytest.mark.task("BR-45")
def test_part_of_a_name_does_not_name_an_instrument() -> None:
    texts = {"D1": "The electronic load is heavy."}

    assert found(texts, "Is the camera heavy?") == ["D1"]
    assert found({"D1": "electronic"}, "Is my load fragile?", LOAD) == ["D1"]


@pytest.mark.task("BR-45")
def test_id_in_the_message_also_stands_for_the_name() -> None:
    texts = {"D1": "The thermal camera is fragile.", "D2": "CAM-01", "D3": "Gloves"}

    assert set(found(texts, "Can Cam-01 drop?")) == {"D1", "D2"}


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    ("message", "equipment", "expected"),
    [
        ("How long can I reserve an oscilloscope?", None, ["P2", "P1"]),
        ("Where do I pick up the camera?", None, ["P3", "M1"]),
        ("Is there a penalty for a late cancellation?", None, ["P1"]),
        ("Which cables does it support?", CAMERA, ["M1", "P3"]),
        ("Who kept it overnight?", None, []),
    ],
)
def test_search_in_the_documents_of_the_product(
    message: str, equipment: Instrument | None, expected: list[str]
) -> None:
    result = DocumentSearch(approved_documents()).search(message, equipment)

    assert [passage.passage_id for passage in result.passages] == expected
