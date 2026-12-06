# Harness adoption report (2026-12-06)

The owner asked for a harness around the repo that keeps the context and experience from the chat that built `build-playbook`, and then for that context to be written into it. See [decision 0004](../decisions/0004-agent-harness.md).

## What was there before

- One skill (`skills/build-playbook/`), a README, a LICENSE, and a `.gitignore` covering `workspaces/`.
- No agent instructions, checks, or CI.
- Everything learned existed only in the chat transcript and in gitignored test runs.

## Files added or changed

| File | Purpose |
|---|---|
| `AGENTS.md` | Always-on rules: layout, the owner's working style, skill rules, testing, and how to record lessons |
| `CLAUDE.md` | Imports `AGENTS.md`, so Claude Code reads the same rules |
| `scripts/check_repo.py` | The enforced checks (below). Standard library, Python 3.9 |
| `scripts/check_install_sync.py` | Compares installed skills with the repo. Local only |
| `scripts/run_py39.py` | Runs skill-creator's 3.10+ viewer on Python 3.9 |
| `.github/workflows/checks.yml` | Runs `check_repo.py` on every PR and every push to `main` |
| `docs/decisions/` (4 records) | Repo layout, memo gate, skill scope, and this harness |
| `docs/failures/` (5 notes) | Flawed worked example, installed-copy drift, README placeholder, validator unusable, `.git` lost in a move |
| `docs/skills/build-playbook.md` | Origin, sources, design choices, test results, owner feedback, changes, open items |
| `docs/testing-skills.md` | The skill-creator loop on this machine, with 8 known gotchas |
| `evals/build-playbook/` | `evals.json` (eval 1 corrected), the meeting-notes-bot fixture, and the iteration 1 benchmark |
| `README.md` | A short "Working on this repo" pointer |

## Rules, and how each is enforced

| Rule | Enforcement |
|---|---|
| Frontmatter is valid: allowed keys, kebab-case name matching the folder, description of at most 1024 characters with no `<`, `>`, or unquoted `: ` | `check_repo.py` |
| SKILL.md stays under 500 lines | `check_repo.py` |
| A skill points only to files that exist | `check_repo.py` |
| No eval or run files inside `skills/<name>/` | `check_repo.py` |
| `workspaces/` stays gitignored | `check_repo.py` |
| README has no placeholders, install commands name the real repo, and every skill has a table row | `check_repo.py` |
| Every skill has `docs/skills/<name>.md` | `check_repo.py` |
| Failure notes have the four sections, and Prevention names a check or a manual review point | `check_repo.py` |
| Decision records are numbered uniquely and have the four sections | `check_repo.py` |
| Paths and links in AGENTS.md, README, docs, and workflows exist | `check_repo.py` |
| `evals/*/evals.json` is valid, ids are unique, and fixtures exist | `check_repo.py` |
| Don't claim an installed copy has a change without checking | `check_install_sync.py`, plus the rule in AGENTS.md |
| Plan first and wait for the owner's OK; branch and PR; commit only when asked | Manual (AGENTS.md). These are working style, not checkable |
| Read worked examples and eval expectations as a skeptic | Manual review (see `docs/failures/flawed-worked-example.md`) |
| Check `git status` after moving the folder | Manual review (see `docs/failures/folder-move-dropped-git.md`) |

## Commands run and results

| Command | Result |
|---|---|
| `python3 scripts/check_repo.py` (final tree) | `check_repo: OK (1 skill(s): build-playbook)` |
| `check_repo.py` against 10 deliberately broken copies (README placeholder, colon in description, dead reference, evals inside the skill, bad name, failure note without a check, duplicate decision, missing eval fixture, `workspaces/` not ignored, missing skill history) | Each one failed with the expected error. A clean copy passed |
| `python3 scripts/check_install_sync.py` | Exit 0. Reported that `build-playbook` DIFFERS at `~/.agents/skills/build-playbook` (npx install of `db85b3a`, before the memo gate) |
| `python3 scripts/check_install_sync.py --strict` | Exit 1, as intended while drift exists |
| `python3 scripts/run_py39.py <script with str \| None hints>` | Ran. The same script fails directly on 3.9 with `TypeError` |
| `ast.parse(..., feature_version=(3, 9))` on `scripts/*.py` | All parse as Python 3.9 |

## Assumptions and follow-up

- **CI hasn't run yet.** It uses the GitHub runner's default `python3` (3.12), while local runs use 3.9. The scripts avoid 3.10+ syntax, but the first PR run is the real test.
- **The installed `build-playbook` is stale.** The owner needs to run `npx skills add mitchelony/mitchel-skills --skill build-playbook -g` (#1 is merged).
- **Eval 1 changed but hasn't been re-run.** Its new expectations (the memo gate, and the yardstick checked against the source data) are untested.
- **Raw runs stay local.** Iteration outputs remain in `workspaces/`, which is gitignored. What mattered from them is summarized in `docs/skills/build-playbook.md`.

## How to tell if the harness works

- Every PR passes `check_repo.py` the first time, or fails with a message that points straight at the fix.
- No new failure note repeats the root cause of an existing one.
- When a skill changes, its `docs/skills/<name>.md` changes in the same PR.
