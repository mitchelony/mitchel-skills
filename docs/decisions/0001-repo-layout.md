# 0001: One repo, one folder per skill, test runs kept out

## Status

Accepted, 2026-12-06.

## Context

The first skill (`build-playbook`) started in a scratch folder, was then moved to `~/Projects/Homebase`, and then the owner asked for `mitchel-skills` to be the top folder and the git repo, with each skill as a subfolder. skill-creator writes eval prompts, test runs, grading files and viewer output next to the skill. `npx skills add` copies a skill's whole folder into every agent the owner uses, so anything left there ships.

## Decision

- `~/Projects/mitchel-skills` is the working folder and the checkout of `mitchelony/mitchel-skills` (public, default branch `main`).
- Each skill lives in `skills/<name>/` and nowhere else. That folder is the single source of truth.
- Eval definitions and small input fixtures live in `evals/<name>/` and are tracked. They hold the experience of testing the skill, and they're needed to re-run tests.
- Test runs live in `workspaces/<name>-workspace/` and are gitignored. They're large, they're machine-specific, and some contain made-up data.
- History and rationale live in `docs/`, not in the skill folder, because the skill's text is read by a model on every use and should only hold what changes its behavior.

## Consequences

- Installs stay lean: only `SKILL.md`, `references/` and `assets/` ship.
- `scripts/check_repo.py` fails if eval or run files appear under `skills/`, and if `workspaces/` stops being ignored.
- Iteration outputs, which include full transcripts, survive only on this machine. Anything worth keeping from a run has to be written into `docs/skills/<name>.md` or `evals/<name>/results/`.
