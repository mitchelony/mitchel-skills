# 0004: Adopt a small agent harness

## Status

Accepted, 2026-12-06.

## Context

The repo was built over one long chat, and most of what was learned lived only in that transcript: the owner's preferences, tool workarounds, test results, and mistakes. The owner asked to keep "all that juicy context and experience" in the repo so future sessions and other agents start from it.

## Decision

- `AGENTS.md` holds the always-on rules. `CLAUDE.md` imports it, so Claude Code and other agents read the same file.
- `scripts/check_repo.py` enforces the rules that can be checked. It's standard-library Python 3.9 because PyYAML isn't installed here. CI runs it on every PR (`.github/workflows/checks.yml`).
- `scripts/check_install_sync.py` reports whether installed copies match the repo. It's local only.
- Lessons go in `docs/failures/`, choices go in `docs/decisions/`, and each skill's story goes in `docs/skills/<name>.md`.

## Consequences

- One instruction file to keep current. The path check fails when it mentions files that no longer exist.
- CI uses the runner's default Python 3, while local runs use 3.9, so the scripts must stay 3.9-compatible.
- New lessons need a note, and the note's Prevention section must name a check or a manual review point.
