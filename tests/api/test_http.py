import pytest

from tests.support.app import Chat
from tests.support.llm import ScriptedLlm
from tests.support.proposals import availability
from tests.support.schedule import all_rows

SCRIPTS = ("app", "conversation", "dom", "draw", "passage", "requests", "reviews")
LONGEST = "Free at 11? " + "x" * 1_988


@pytest.mark.task("ENB-06", "BR-42")
@pytest.mark.parametrize("text", ["", "   ", "\n\t ", LONGEST + "x"])
def test_blank_or_too_long_text_is_refused(
    chat: Chat, llm: ScriptedLlm, text: str
) -> None:
    response = chat.http.post(
        f"/api/sessions/{chat.session_id}/messages", json={"epoch": 1, "text": text}
    )

    assert response.status_code == 422
    assert llm.requests == []


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize(
    "body",
    [
        pytest.param(r'{"epoch": 1, "text": "Free \ud800"}', id="lone surrogate"),
        pytest.param('{"epoch": NaN, "text": "Free?"}', id="NaN"),
        pytest.param('{"epoch": Infinity, "text": "Free?"}', id="Infinity"),
        pytest.param('{"epoch": -1e999, "text": "Free?"}', id="too large"),
        pytest.param('{"epoch": 1.5, "text": "Free?"}', id="fraction"),
        pytest.param('{"epoch": "1", "text": "Free?"}', id="number as text"),
        pytest.param('{"epoch": true, "text": "Free?"}', id="true"),
        pytest.param('{"epoch": 1, "text": NaN}', id="NaN as text"),
        pytest.param('{"text": "Free?"}', id="no epoch"),
        pytest.param('{"epoch": 1, "te', id="broken JSON"),
    ],
)
def test_body_that_is_not_permitted_is_refused(
    chat: Chat, llm: ScriptedLlm, body: str
) -> None:
    response = chat.http.post(
        f"/api/sessions/{chat.session_id}/messages",
        content=body,
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 422
    assert llm.requests == []


@pytest.mark.task("ENB-06")
def test_retry_with_an_epoch_that_is_no_number_is_refused(chat: Chat) -> None:
    response = chat.http.post(
        f"/api/sessions/{chat.session_id}/retry",
        content='{"epoch": NaN}',
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 422


@pytest.mark.task("ENB-06", "BR-42")
def test_longest_text_is_accepted(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(availability())

    chat.send(LONGEST)

    assert [len(request.message) for request in llm.requests] == [2_000]


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("host", ["127.0.0.1", "127.0.0.1:8000", "localhost:8000"])
def test_local_host_name_is_accepted(chat: Chat, host: str) -> None:
    assert chat.http.get("/", headers={"Host": host}).status_code == 200


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("host", ["lab.example", "127.0.0.1.lab.example", "10.0.0.1"])
def test_other_host_name_is_refused(chat: Chat, host: str) -> None:
    response = chat.http.post("/api/sessions", headers={"Host": host})

    assert response.status_code == 400


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize(
    ("path", "content_type"),
    [
        ("/", "text/html"),
        *((f"/static/{name}.js", "text/javascript") for name in SCRIPTS),
        ("/static/borrowbay.css", "text/css"),
        ("/static/fonts/hanken-grotesk-latin.woff2", "font/woff2"),
    ],
)
def test_page_and_its_files_have_the_security_policy(
    chat: Chat, path: str, content_type: str
) -> None:
    response = chat.http.get(path)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith(content_type)
    assert response.headers["Content-Security-Policy"] == "default-src 'self'"


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("path", ["/docs", "/redoc", "/openapi.json"])
def test_no_other_page_exists(chat: Chat, path: str) -> None:
    assert chat.http.get(path).status_code == 404


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize(
    ("action", "body"),
    [
        ("confirm", '{"epoch": 1}'),
        ("confirm", '{"pending_action_id": "x"}'),
        ("confirm", '{"epoch": 1, "pending_action_id": 7}'),
        ("confirm", '{"epoch": "1", "pending_action_id": "x"}'),
        ("back", '{"epoch": 1, "pending_action_id": null}'),
        ("back", '{"epoch": 1.5, "pending_action_id": "x"}'),
        ("member", '{"epoch": 1}'),
        ("member", '{"epoch": 1, "member_id": "Leo"}'),
        ("member", '{"epoch": 1, "member_id": "zoe"}'),
        ("member", '{"epoch": 1, "member_id": null}'),
        ("reset", "{}"),
        ("reset", '{"epoch": true}'),
        ("reset", ""),
    ],
)
def test_decision_with_a_body_that_the_page_never_sends_is_refused(
    chat: Chat, action: str, body: str
) -> None:
    before = all_rows(chat.database)

    response = chat.http.post(
        f"/api/sessions/{chat.session_id}/{action}",
        content=body,
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 422
    assert chat.entries == []
    assert chat.state().epoch == 1
    assert all_rows(chat.database) == before
