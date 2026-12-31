from collections.abc import Iterator
from dataclasses import replace

import pytest
from playwright.sync_api import Page

from borrowbay.app import Parts, create_app, real_parts
from borrowbay.ids import RandomIds
from borrowbay.settings import Settings
from tests.support.faults import Faults, write_fails_at
from tests.support.llm import ScriptedLlm
from tests.support.screen import HeldReplies, RestartableSessions, Screen
from tests.support.server import serving


@pytest.fixture
def parts(settings: Settings, llm: ScriptedLlm, faults: Faults) -> Parts:
    return replace(
        real_parts(settings),
        llm=llm,
        sessions=RestartableSessions(RandomIds()),
        connect_read=lambda: faults.read(),
        connect_write=lambda: faults.write(),
    )


@pytest.fixture
def new_screen(page: Page, settings: Settings, parts: Parts) -> Iterator[Screen]:
    """The application runs, but the page is not open yet."""
    assert isinstance(parts.sessions, RestartableSessions)
    with serving(create_app(settings, parts)) as address:
        yield Screen(page, parts.sessions, address)
        page.goto("about:blank")


@pytest.fixture
def screen(new_screen: Screen) -> Screen:
    new_screen.open()
    return new_screen


@pytest.fixture
def confirms(reviewed: Screen, faults: Faults, settings: Settings) -> HeldReplies:
    """Two answers: the first Confirm was not saved, the second was saved."""
    replies = HeldReplies(reviewed.page, "**/confirm")
    faults.write = write_fails_at(settings.database_path, "INSERT", "UPDATE")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    faults.end()
    reviewed.confirm_button.click()
    replies.wait_for(2)
    return replies
