import datetime as dt
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from pydantic import SecretStr, ValidationError

from borrowbay import settings as settings_module
from borrowbay.settings import LIBRARY, Settings

KEY = "sk-or-" + "planted-0123456789"
VALID_MODEL = {
    "BORROWBAY_LLM_API_KEY": KEY,
    "BORROWBAY_LLM_MODEL": "lab/tiny-1",
    "BORROWBAY_LLM_PROVIDER": "somewhere/fast",
}


def start_with(
    folder: Path, environment: dict[str, str]
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "borrowbay"],
        cwd=folder,
        env=environment,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )


@pytest.mark.task("ENB-02")
@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("LLM_BASE_URL", "http://models.example/v1"),
        ("LLM_BASE_URL", "ftp://127.0.0.1/v1"),
        ("LLM_BASE_URL", "https://"),
        ("LLM_BASE_URL", "models"),
        ("LLM_BASE_URL", "https://models.example:abc/v1"),
        ("LLM_BASE_URL", "https://models.example:65536/v1"),
        ("LLM_BASE_URL", "http://[::1/v1"),
        ("LLM_BASE_URL", "https://planted-user:planted-word@models.example/v1"),
        ("LLM_BASE_URL", "http://planted-user@127.0.0.1:9/v1"),
        ("LLM_BASE_URL", "http://:planted-word@127.0.0.1:9/v1"),
        ("LLM_MODEL", "lab/tiny-1:free"),
        ("LLM_MODEL", "lab/tiny-1:nitro"),
        ("LLM_MODEL", "lab/tiny-1:floor"),
        ("LLM_MODEL", "lab/tiny-1:exacto"),
        ("LLM_MODEL", "lab/tiny-1:batch"),
        ("LLM_MODEL", ""),
        ("LLM_MODEL", "  "),
        ("LLM_PROVIDER", ""),
        ("LLM_PROVIDER", "  "),
        ("LLM_REASONING", "medium"),
        ("LLM_MAX_TOKENS", "255"),
        ("LLM_MAX_TOKENS", "8193"),
        ("LLM_TIMEOUT_SECONDS", "0"),
        ("LLM_TIMEOUT_SECONDS", "30.5"),
        ("LLM_TIMEOUT_SECONDS", "nan"),
        ("TURN_LIMIT_SECONDS", "0"),
        ("TURN_LIMIT_SECONDS", "90.5"),
        ("CLOCK", "tomorrow"),
        ("CLOCK", "2027-03-02"),
        ("CLOCK", "2027-03-02T09:00+01:00"),
        ("CLOCK", "9999-12-31T09:00"),
        ("DATABASE_PATH", "a-file/schedule.db"),
        ("LOG_PATH", "data/../data/borrowbay.db"),
        ("EXPORT_PATH", "data/../data/borrowbay.db"),
        ("EXPORT_PATH", "data/request-log.jsonl"),
        ("INDEX_PATH", "a-file/index.db"),
        ("INDEX_PATH", "data/../data/borrowbay.db"),
        ("INDEX_PATH", "data/request-log.jsonl"),
        ("INDEX_PATH", "data/../request-log.json"),
        ("RETRIEVAL_MODE", "best"),
        ("RETRIEVAL_TIMEOUT_SECONDS", "0"),
        ("RETRIEVAL_TIMEOUT_SECONDS", "10.5"),
        ("RETRIEVAL_TIMEOUT_SECONDS", "nan"),
        *(
            (f"{name}_MODEL", f"lab/tiny-1{suffix}")
            for name in ("EMBEDDING", "RERANK")
            for suffix in (":free", ":nitro", ":floor", ":exacto", ":batch")
        ),
        ("PORT", "1023"),
        ("PORT", "65536"),
    ],
)
def test_wrong_setting_stops_the_start_and_is_named(
    tmp_path: Path, name: str, value: str
) -> None:
    (tmp_path / "a-file").touch()

    result = start_with(tmp_path, VALID_MODEL | {f"BORROWBAY_{name}": value})

    assert result.returncode == 1
    lines = result.stderr.splitlines()
    assert [line.partition(":")[0] for line in lines] == [f"BORROWBAY_{name}"]
    assert "planted" not in result.stdout + result.stderr
    assert KEY not in result.stdout + result.stderr


@pytest.mark.task("ENB-02")
def test_every_wrong_setting_is_named(tmp_path: Path) -> None:
    result = start_with(
        tmp_path,
        {
            "BORROWBAY_LLM_API_KEY": KEY,
            "BORROWBAY_LLM_BASE_URL": "models",
            "BORROWBAY_PORT": "x",
        },
    )

    assert result.returncode == 1
    named = {line.partition(":")[0] for line in result.stderr.splitlines()}
    assert named == {
        "BORROWBAY_LLM_BASE_URL",
        "BORROWBAY_LLM_MODEL",
        "BORROWBAY_PORT",
    }
    assert KEY not in result.stdout + result.stderr


@pytest.mark.task("ENB-02")
def test_settings_file_that_is_not_utf_8_stops_the_start_and_is_named(
    tmp_path: Path,
) -> None:
    content = f"BORROWBAY_LLM_API_KEY={KEY}\nBORROWBAY_LLM_MODEL=caf\u00e9\n"
    (tmp_path / ".env").write_bytes(content.encode("latin-1"))

    result = start_with(tmp_path, {})

    assert result.returncode == 1
    assert result.stderr == ".env: the file is not UTF-8 text\n"
    assert KEY not in result.stdout


@pytest.mark.task("ENB-02")
def test_key_in_a_wrong_base_url_is_not_printed(tmp_path: Path) -> None:
    result = start_with(
        tmp_path, {"BORROWBAY_LLM_BASE_URL": f"https://models.example:{KEY}/v1"}
    )

    assert result.returncode == 1
    assert result.stderr.startswith("BORROWBAY_LLM_BASE_URL: ")
    assert KEY not in result.stdout + result.stderr


@pytest.mark.task("ENB-02")
def test_last_day_with_a_booking_day_is_accepted() -> None:
    last = dt.datetime(9999, 12, 30, 23, 59)

    assert Settings(clock=last).clock == last


@pytest.mark.task("ENB-02")
def test_name_that_is_no_setting_is_left_out(tmp_path: Path) -> None:
    line = "BORROWBAY_LAB_ZONE=America/New_York\n"  # was a setting before M9
    (tmp_path / ".env").write_text(line)

    assert "lab_zone" not in Settings().model_dump()


@pytest.mark.task("ENB-02")
def test_defaults(tmp_path: Path) -> None:
    assert Settings().model_dump() == {
        "llm_api_key": None,
        "llm_base_url": "https://openrouter.ai/api/v1",
        "llm_model": "deepseek/deepseek-v4.1-flash-1214",
        "llm_provider": "primeintellect",
        "llm_reasoning": "none",
        "llm_max_tokens": 1024,
        "llm_timeout_seconds": 30,
        "turn_limit_seconds": 90,
        "clock": dt.datetime(2027, 1, 14, 9, 0),
        "database_path": Path("data/borrowbay.db"),
        "log_path": Path("data/request-log.jsonl"),
        "library_path": LIBRARY,
        "index_path": Path("data/library-index.db"),
        "retrieval_mode": "hybrid_rerank",
        "embedding_model": "qwen/qwen3-embedding-8b",
        "embedding_provider": "primeintellect/bf16",
        "rerank_model": "nvidia/nemotron-3.5-rerank-8b",
        "rerank_provider": "deepinfra/fp16",
        "retrieval_timeout_seconds": 10,
        "answer_steps": "full",
        "answer_reasoning": "none",
        "answer_max_tokens": 4096,
        "export_path": Path("request-log.json"),
        "port": 8000,
    }
    assert (tmp_path / "data").is_dir()


@pytest.mark.task("ENB-02")
def test_environment_comes_before_the_file_and_an_empty_value_is_absent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / ".env").write_text(
        "BORROWBAY_PORT=2001\nBORROWBAY_LLM_MAX_TOKENS=300\nBORROWBAY_LLM_REASONING=\n"
    )
    monkeypatch.setenv("BORROWBAY_PORT", "2002")
    monkeypatch.setenv("BORROWBAY_LLM_MAX_TOKENS", "")

    settings = Settings()

    assert settings.port == 2002
    assert settings.llm_max_tokens == 300
    assert settings.llm_reasoning == "none"


@pytest.mark.task("ENB-02")
@pytest.mark.parametrize(
    "base_url",
    ["https://models.example/v1", "http://127.0.0.1:9/v1", "http://localhost:9/v1"],
)
@pytest.mark.parametrize("provider", [None, "", " \t"])
def test_other_host_needs_no_provider(base_url: str, provider: str | None) -> None:
    settings = Settings(
        llm_api_key=SecretStr(KEY),
        llm_base_url=base_url,
        llm_model="lab/tiny-1",
        llm_provider=provider,
    )

    assert settings.llm_provider is None


OPENROUTER_URLS = [
    "https://openrouter.ai/api/v1",
    "https://openrouter.ai./api/v1",
    "https://OpenRouter.ai:443/api/v1",
]
OTHER_URLS = [
    "https://models.example/v1",
    "https://openrouter.ai.models.example/v1",
    "http://127.0.0.1:9/v1",
]


@pytest.mark.task("ENB-12")
@pytest.mark.parametrize("base_url", OPENROUTER_URLS)
@pytest.mark.parametrize("blank", [None, "", " \t"])
def test_openrouter_without_model_and_provider_gets_the_default_pair(
    base_url: str, blank: str | None
) -> None:
    settings = Settings(
        llm_api_key=SecretStr(KEY),
        llm_base_url=base_url,
        llm_model=blank,
        llm_provider=blank,
    )

    assert settings.llm_model == "deepseek/deepseek-v4.1-flash-1214"
    assert settings.llm_provider == "primeintellect"


@pytest.mark.task("ENB-12")
@pytest.mark.parametrize("base_url", [None, *OPENROUTER_URLS])
@pytest.mark.parametrize("blank", [None, "", "  "])
@pytest.mark.parametrize(
    ("given", "missing"), [("MODEL", "PROVIDER"), ("PROVIDER", "MODEL")]
)
def test_one_of_model_and_provider_alone_stops_the_start(
    monkeypatch: pytest.MonkeyPatch,
    base_url: str | None,
    blank: str | None,
    given: str,
    missing: str,
) -> None:
    monkeypatch.setenv("BORROWBAY_LLM_API_KEY", KEY)
    monkeypatch.setenv(f"BORROWBAY_LLM_{given}", "invented/one")
    if base_url:
        monkeypatch.setenv("BORROWBAY_LLM_BASE_URL", base_url)
    if blank is not None:
        monkeypatch.setenv(f"BORROWBAY_LLM_{missing}", blank)

    with pytest.raises(ValidationError) as refused:
        Settings()

    names = [problem["loc"] for problem in refused.value.errors()]
    assert names == [(f"llm_{missing.lower()}",)]


@pytest.mark.task("ENB-12")
def test_model_alone_gets_no_provider_without_a_key() -> None:
    assert Settings(llm_model="invented/one").llm_provider is None
    assert Settings(llm_provider="invented-host").llm_model is None


@pytest.mark.task("ENB-12")
@pytest.mark.parametrize("base_url", OTHER_URLS)
def test_other_host_gets_no_default(base_url: str) -> None:
    settings = Settings(llm_base_url=base_url)

    assert (settings.llm_model, settings.llm_provider) == (None, None)
    with pytest.raises(ValidationError, match="a key needs a model"):
        Settings(llm_base_url=base_url, llm_api_key=SecretStr(KEY))


@pytest.mark.task("ENB-02")
@pytest.mark.parametrize("host", ["openrouter.ai.", "OpenRouter.ai.:443"])
def test_openrouter_with_a_final_dot_needs_a_provider(
    tmp_path: Path, host: str
) -> None:
    result = start_with(
        tmp_path,
        VALID_MODEL
        | {
            "BORROWBAY_LLM_BASE_URL": f"https://{host}/api/v1",
            "BORROWBAY_LLM_PROVIDER": " ",
        },
    )

    assert result.returncode == 1
    assert result.stderr.startswith("BORROWBAY_LLM_PROVIDER: ")


@pytest.mark.task("ENB-02")
@pytest.mark.parametrize(
    ("port", "max_tokens", "timeout"), [(1024, 256, 0.05), (65535, 8192, 30)]
)
def test_limits_are_accepted(port: int, max_tokens: int, timeout: float) -> None:
    settings = Settings(
        port=port, llm_max_tokens=max_tokens, llm_timeout_seconds=timeout
    )

    assert (settings.port, settings.llm_max_tokens) == (port, max_tokens)
    assert settings.llm_timeout_seconds == timeout


@pytest.mark.task("ENB-02")
@pytest.mark.parametrize(
    ("name", "accepted", "refused"),
    [
        ("answer_steps", ["compose", "full"], ["plan", "Full"]),
        (
            "answer_reasoning",
            ["none", "low", "medium", "high", "omit"],
            ["minimal", "High"],
        ),
        ("answer_max_tokens", [256, 16384], [255, 16385]),
    ],
)
def test_settings_of_an_answer(
    monkeypatch: pytest.MonkeyPatch,
    name: str,
    accepted: list[Any],
    refused: list[Any],
) -> None:
    for value in accepted:
        monkeypatch.setenv(f"BORROWBAY_{name.upper()}", str(value))
        assert Settings().model_dump()[name] == value
    for value in refused:
        monkeypatch.setenv(f"BORROWBAY_{name.upper()}", str(value))
        with pytest.raises(ValidationError) as error:
            Settings()
        assert [item["loc"] for item in error.value.errors()] == [(name,)]


# The models of the search


SEARCH_MODELS = ("embedding", "rerank")


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("name", SEARCH_MODELS)
@pytest.mark.parametrize("base_url", OPENROUTER_URLS)
@pytest.mark.parametrize("blank", [None, "", " \t"])
def test_search_models_get_their_own_default_pair(
    monkeypatch: pytest.MonkeyPatch, name: str, base_url: str, blank: str | None
) -> None:
    pair = ("invented/default", "invented-host/fast")
    monkeypatch.setitem(settings_module.DEFAULT_PAIRS, name, pair)
    values: dict[str, Any] = {f"{name}_model": blank, f"{name}_provider": blank}

    settings = Settings(llm_base_url=base_url, llm_api_key=SecretStr(KEY), **values)

    found = settings.model_dump()
    assert (found[f"{name}_model"], found[f"{name}_provider"]) == pair
    (other,) = set(SEARCH_MODELS) - {name}
    other_pair = (found[f"{other}_model"], found[f"{other}_provider"])
    assert other_pair == settings_module.DEFAULT_PAIRS[other]
    assert settings.llm_model == "deepseek/deepseek-v4.1-flash-1214"


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("name", SEARCH_MODELS)
@pytest.mark.parametrize("base_url", OTHER_URLS)
def test_other_host_gets_no_default_for_the_search(
    monkeypatch: pytest.MonkeyPatch, name: str, base_url: str
) -> None:
    pair = ("invented/default", "invented-host/fast")
    monkeypatch.setitem(settings_module.DEFAULT_PAIRS, name, pair)

    found = Settings(llm_base_url=base_url).model_dump()

    assert (found[f"{name}_model"], found[f"{name}_provider"]) == (None, None)


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("name", SEARCH_MODELS)
@pytest.mark.parametrize("given", ["model", "provider"])
def test_one_of_a_pair_of_the_search_alone_stops_the_start(
    monkeypatch: pytest.MonkeyPatch, name: str, given: str
) -> None:
    pair = ("invented/default", "invented-host/fast")
    monkeypatch.setitem(settings_module.DEFAULT_PAIRS, name, pair)
    monkeypatch.setenv("BORROWBAY_LLM_API_KEY", KEY)
    monkeypatch.setenv(f"BORROWBAY_{name.upper()}_{given.upper()}", "invented/one")

    with pytest.raises(ValidationError) as refused:
        Settings()

    names = [problem["loc"] for problem in refused.value.errors()]
    assert names == [(f"{name}_provider",)]


@pytest.mark.task("ENB-15")
def test_key_needs_no_model_of_the_search_and_other_host_no_provider() -> None:
    settings = Settings(
        llm_api_key=SecretStr(KEY),
        llm_base_url="http://127.0.0.1:9/v1",
        llm_model="lab/tiny-1",
        embedding_model="lab/embedder",
        rerank_model=" ",
        rerank_provider="",
    )

    assert (settings.embedding_model, settings.embedding_provider) == (
        "lab/embedder",
        None,
    )
    assert (settings.rerank_model, settings.rerank_provider) == (None, None)
