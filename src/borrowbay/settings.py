"""Settings from the environment, then `.env`, then the default."""

import datetime as dt
import ipaddress
from pathlib import Path
from typing import Annotated, Any, Literal
from urllib.parse import urlsplit

from pydantic import (
    BeforeValidator,
    Field,
    NaiveDatetime,
    SecretStr,
    ValidationInfo,
    field_validator,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict

OPENROUTER_HOST = "openrouter.ai"
LIBRARY = Path(__file__).with_name("content") / "library"
# Chosen together at M1b, so they apply only as a pair. `.env.example` repeats them.
DEFAULT_MODEL = "deepseek/deepseek-v4.1-flash-1214"
DEFAULT_PROVIDER = "primeintellect"
# A model and its provider for each use. The stored vectors are of this embedding model.
DEFAULT_PAIRS = {
    "llm": (DEFAULT_MODEL, DEFAULT_PROVIDER),
    "embedding": ("qwen/qwen3-embedding-8b", "primeintellect/bf16"),
    "rerank": ("nvidia/nemotron-3.5-rerank-8b", "deepinfra/fp16"),
}
ROUTING_SUFFIXES = (":free", ":nitro", ":floor", ":exacto", ":batch")


def is_loopback(host: str) -> bool:
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def _is_openrouter(base_url: str) -> bool:
    try:
        host = urlsplit(base_url).hostname or ""
    except ValueError:
        return False
    return host.removesuffix(".") == OPENROUTER_HOST


def _is_blank(value: str | None) -> bool:
    return value is None or not value.strip()


def _require_a_time(value: Any) -> Any:
    if isinstance(value, str) and "T" not in value:
        raise ValueError("give a date and a time, for example 2027-01-14T09:00")
    return value


class Settings(BaseSettings):
    """A rule across fields is on the later field, so no error holds the key."""

    model_config = SettingsConfigDict(
        env_prefix="BORROWBAY_",
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
        frozen=True,
        hide_input_in_errors=True,
    )

    llm_api_key: SecretStr | None = None
    llm_base_url: str = f"https://{OPENROUTER_HOST}/api/v1"
    llm_model: str | None = None
    llm_provider: str | None = None
    llm_reasoning: Literal["none", "low", "omit"] = "none"
    llm_max_tokens: int = Field(default=1024, ge=256, le=8192)
    llm_timeout_seconds: float = Field(default=30, gt=0, le=30)
    turn_limit_seconds: float = Field(default=90, gt=0, le=90)
    clock: Annotated[NaiveDatetime, BeforeValidator(_require_a_time)] = dt.datetime(
        2027, 1, 14, 9, 0
    )
    database_path: Path = Path("data/borrowbay.db")
    log_path: Path = Path("data/request-log.jsonl")
    library_path: Path = LIBRARY
    export_path: Path = Path("request-log.json")
    index_path: Path = Path("data/library-index.db")
    retrieval_mode: Literal[
        "keyword", "fulltext", "vector", "hybrid", "hybrid_rerank"
    ] = "hybrid_rerank"
    embedding_model: str | None = None
    embedding_provider: str | None = None
    rerank_model: str | None = None
    rerank_provider: str | None = None
    retrieval_timeout_seconds: float = Field(default=10, gt=0, le=10)
    answer_steps: Literal["compose", "full"] = "full"
    # For `plan`, `compose` and `verify`. `propose` keeps the values of `llm_`.
    answer_reasoning: Literal["none", "low", "medium", "high", "omit"] = "none"
    answer_max_tokens: int = Field(default=4096, ge=256, le=16384)
    port: int = Field(default=8000, ge=1024, le=65535)

    @model_validator(mode="before")
    @classmethod
    def _default_pairs(cls, values: dict[str, Any]) -> dict[str, Any]:
        base_url = values.get("llm_base_url", cls.model_fields["llm_base_url"].default)
        if not _is_openrouter(base_url):
            return values
        for use, pair in DEFAULT_PAIRS.items():
            names = (f"{use}_model", f"{use}_provider")
            if all(_is_blank(values.get(name)) for name in names):
                values = values | dict(zip(names, pair, strict=True))
        return values

    @field_validator("llm_base_url")
    @classmethod
    def _https_or_loopback(cls, value: str) -> str:
        try:
            url = urlsplit(value)
            _ = url.port  # raises for a wrong port
        except ValueError:
            # The message of urllib repeats a part of the address.
            raise ValueError("not a valid address") from None
        if url.username is not None or url.password is not None:
            raise ValueError("leave out the user and the password")
        host = url.hostname or ""
        if host and (
            url.scheme == "https" or (url.scheme == "http" and is_loopback(host))
        ):
            return value
        raise ValueError("use https, or http for a loopback address")

    @field_validator("llm_model", "embedding_model", "rerank_model")
    @classmethod
    def _exact_model(cls, value: str | None, info: ValidationInfo) -> str | None:
        if _is_blank(value):
            # Without a model of the search, C-14 has a fallback.
            if info.field_name == "llm_model" and info.data.get("llm_api_key"):
                raise ValueError("a key needs a model")
            return None
        if value and value.endswith(ROUTING_SUFFIXES):
            raise ValueError("a suffix that changes routing or limits is not permitted")
        return value

    @field_validator("llm_provider", "embedding_provider", "rerank_provider")
    @classmethod
    def _pinned_provider(cls, value: str | None, info: ValidationInfo) -> str | None:
        model = str(info.field_name).replace("_provider", "_model")
        # A model that is wrong has its own error and is not in the data.
        if info.data.get("llm_api_key") and model in info.data:
            has_model = info.data[model] is not None
            is_openrouter = _is_openrouter(info.data.get("llm_base_url", ""))
            if has_model and is_openrouter and _is_blank(value):
                raise ValueError("OpenRouter needs a provider")
            if not has_model and not _is_blank(value):
                raise ValueError("a provider needs a model")
        return None if _is_blank(value) else value

    @field_validator("clock")
    @classmethod
    def _has_a_booking_day(cls, value: dt.datetime) -> dt.datetime:
        if value.date() == dt.date.max:
            raise ValueError("the calendar has no day after this one")
        return value

    @field_validator("database_path", "index_path")
    @classmethod
    def _create_folder(cls, value: Path) -> Path:
        try:
            value.parent.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise ValueError("the folder cannot be created") from error
        return value

    @field_validator("log_path")
    @classmethod
    def _apart_from_the_database(cls, value: Path, info: ValidationInfo) -> Path:
        database = info.data.get("database_path")
        if database is not None and value.resolve() == database.resolve():
            raise ValueError("the log and the database need different files")
        return value

    @field_validator("export_path", "index_path")
    @classmethod
    def _apart_from_the_files_before(cls, value: Path, info: ValidationInfo) -> Path:
        names = ("database_path", "log_path", "export_path")
        others = [info.data.get(name) for name in names]
        if value.resolve() in [path.resolve() for path in others if path is not None]:
            raise ValueError("another setting has the same file")
        return value
