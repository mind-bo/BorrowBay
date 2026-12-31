"""The one-command check. It stops at the first failure and names the step."""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
TOOLS = Path(sys.executable).parent
FULLY_COVERED = ",".join(
    [
        "src/borrowbay/slot_rules.py",
        "src/borrowbay/schedule/writer.py",
        "src/borrowbay/turns/decisions.py",
        "src/borrowbay/turns/proposal_check.py",
    ]
)

Command = list[str]


def steps(browser_channel: str | None) -> list[tuple[str, list[Command]]]:
    browser = ["pytest", "tests/browser"]
    if browser_channel:
        browser += ["--browser-channel", browser_channel]
    tests = ["pytest", "tests", "--ignore=tests/browser", "--ignore=tests/meta"]
    coverage = ["coverage", "report", f"--include={FULLY_COVERED}", "--fail-under=100"]
    return [
        ("format", [["ruff", "format", "--check", "."]]),
        # The next step reports the banned calls under their own name.
        ("lint", [["ruff", "check", "--ignore", "TID251", "."]]),
        ("banned calls", [["ruff", "check", "--select", "TID251", "."]]),
        ("types", [["mypy"]]),
        ("imports", [["lint-imports"]]),
        ("tests without a browser", [[*tests, "--cov", "--cov-branch"], coverage]),
        ("browser tests", [browser]),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser-channel", help="for example chrome")
    all_steps = steps(parser.parse_args().browser_channel)
    for number, (name, commands) in enumerate(all_steps, start=1):
        print(f"\n== {number}/{len(all_steps)} {name}", flush=True)
        for tool, *arguments in commands:
            result = subprocess.run([TOOLS / tool, *arguments], cwd=ROOT, check=False)  # noqa: S603
            if result.returncode != 0:
                print(f"\nFAILED: step {number}, {name}")
                return 1
    print("\nAll steps passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
