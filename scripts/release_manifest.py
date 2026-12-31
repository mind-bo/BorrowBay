"""Write `release-manifest.json`: what exactly is released (ENB-13).

uv run python scripts/release_manifest.py
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from pydantic import ValidationError
from pydantic_settings import PydanticBaseSettingsSource

from borrowbay.settings import DEFAULT_PAIRS, LIBRARY, Settings

ROOT = Path(__file__).parents[1]
MANIFEST = "release-manifest.json"
RELEASED = ("src", "pyproject.toml", "uv.lock")
CONTENT = "src/borrowbay/content"
VECTORS = f"{CONTENT}/library/vectors.npz"
GROUPS = {
    "prompts": "src/borrowbay/llm/prompts/",
    "short_documents": f"{CONTENT}/documents.json",
    "library": f"{CONTENT}/library/",
    "stored_vectors": VECTORS,
    "starting_data": f"{CONTENT}/starting_schedule.json",
}


class DefaultSettings(Settings):
    @classmethod
    def settings_customise_sources(
        cls, *_: Any, **__: Any
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return ()


def git(*arguments: str) -> bytes:
    command = ["git", *arguments]
    return subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, check=True).stdout  # noqa: S603


def refuse_open_changes() -> None:
    arguments = ("status", "--porcelain", "--untracked-files=all", "--", *RELEASED)
    if changes := git(*arguments).decode():
        raise ValueError(f"commit these changes first:\n{changes}")


def hashes_of_the_commit() -> dict[str, str]:
    """The SHA-256 of each released file, from the bytes that Git holds."""
    listed = git("ls-tree", "-r", "-z", "--name-only", "HEAD", "--", *RELEASED)
    names = sorted(filter(None, listed.decode().split("\0")))
    return {
        name: hashlib.sha256(git("cat-file", "blob", f"HEAD:{name}")).hexdigest()
        for name in names
    }


def path_in_the_project(name: str, path: Path) -> str:
    if path == LIBRARY:
        return f"{CONTENT}/library"
    root, path = ROOT.resolve(), (ROOT / path).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"the setting {name} is a path outside the project")
    return path.relative_to(root).as_posix()


def refuse_a_secret_in_the_address(settings: Settings) -> None:
    """`Settings` itself refuses a user and a password."""
    url = urlsplit(settings.llm_base_url)
    if url.query or url.fragment:
        raise ValueError("the setting llm_base_url has more than an address")


def without_the_key(settings: Settings) -> dict[str, Any]:
    values = settings.model_dump(mode="json", exclude={"llm_api_key"})
    paths = {
        name: path_in_the_project(name, value)
        for name, value in settings
        if isinstance(value, Path)
    }
    return values | paths


def manifest(settings: Settings) -> dict[str, Any]:
    refuse_open_changes()
    refuse_a_secret_in_the_address(settings)
    files = hashes_of_the_commit()
    values = without_the_key(settings)
    defaults = without_the_key(DefaultSettings())
    released = json.dumps({"files": files, "settings": values}, sort_keys=True)
    return {
        "commit": git("rev-parse", "HEAD").decode().strip(),
        "release_hash": hashlib.sha256(released.encode()).hexdigest(),
        "models": {
            use: {
                "model": values[f"{use}_model"],
                "provider": values[f"{use}_provider"],
            }
            for use in DEFAULT_PAIRS
        },
        "settings": values,
        "settings_not_default": [
            name for name, value in values.items() if value != defaults[name]
        ],
        "sha256": {
            group: {
                name: value
                for name, value in files.items()
                if name.startswith(place) and (name != VECTORS or place == VECTORS)
            }
            for group, place in GROUPS.items()
        },
    }


def main() -> int:
    try:
        content = manifest(Settings())
    except ValidationError as error:  # it can contain the key
        names = [str(problem["loc"][0]) for problem in error.errors()]
        print(f"Wrong settings: {', '.join(names)}", file=sys.stderr)
        return 1
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"No manifest was written: {error}", file=sys.stderr)
        return 1
    text = json.dumps(content, indent=2, ensure_ascii=False) + "\n"
    (ROOT / MANIFEST).write_text(text, encoding="utf-8", newline="\n")
    print(f"{MANIFEST}: release hash {content['release_hash']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
