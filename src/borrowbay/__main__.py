"""The command `borrowbay`."""

import argparse
import asyncio
import logging
import sys

import uvicorn
from pydantic import ValidationError

from borrowbay.app import build_vector_file, create_app, real_parts
from borrowbay.request_log import export_log
from borrowbay.settings import Settings


def main() -> int:
    parser = argparse.ArgumentParser(prog="borrowbay", description="Start BorrowBay.")
    parser.add_argument(
        "command",
        nargs="?",
        choices=["export-log", "build-vectors"],
        help="write the request log as one JSON file, or the vectors of the document "
        "library, and do not start",
    )
    command = parser.parse_args().command
    try:
        settings = Settings()
    except ValidationError as error:
        # The exception object can contain the key, so only names and messages go out.
        for problem in error.errors(include_input=False, include_context=False):
            name = str(problem["loc"][0]).upper()
            print(f"BORROWBAY_{name}: {problem['msg']}", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(".env: the file is not UTF-8 text", file=sys.stderr)
        return 1
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    if command == "export-log":
        return _export_log(settings)
    if command == "build-vectors":
        return _build_vectors(settings)
    app = create_app(settings, real_parts(settings))
    uvicorn.run(app, host="127.0.0.1", port=settings.port, workers=1)
    return 0


def _export_log(settings: Settings) -> int:
    try:
        number = export_log(settings.log_path, settings.export_path)
    except (OSError, ValueError) as error:
        print(f"The log was not exported and no file changed: {error}", file=sys.stderr)
        return 1
    print(f"{settings.export_path}: {number} entries")
    return 0


def _build_vectors(settings: Settings) -> int:
    try:
        print(asyncio.run(build_vector_file(settings)))
    except KeyboardInterrupt:
        reason = "interrupted"
    except Exception as error:  # noqa: BLE001 - one sentence, whatever the cause
        reason = str(error) or type(error).__name__
    else:
        return 0
    print(
        f"This command built no vectors and changed no file: {reason}",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
