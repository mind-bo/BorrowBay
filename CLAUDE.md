Read verify/STATE.md first, then the brief it names.
Contract: docs/contract.md. Loop, templates, limits: docs/plan/06-verification-loop.md.
Check: uv run python scripts/check.py. It must pass before each hand-off.
If the Playwright browser cannot be downloaded, add --browser-channel chrome. Never run the download in the cloud environment.
Every behaviour starts with a failing test from an acceptance criterion or the contract.
Invent your own test data. Never open, search or copy the evaluation repository.
Work only in the folder of your branch. Never commit to baseline or to an accepted branch.
Never create, merge into or push to a branch named main. It belongs to the user.
Never change docs/, product data or a limit without the decision of 06 section 7.
Never print or commit a key.
Never write that the user approved something without the quoted message.
