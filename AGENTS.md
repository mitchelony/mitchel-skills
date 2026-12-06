# Agent guide: mitchel-skills

This repo holds the owner's personal agent skills (the `SKILL.md` format) and publishes them on GitHub as `mitchelony/mitchel-skills`. People install them with `npx skills add mitchelony/mitchel-skills`. Read this file before you change anything. It has the rules, plus pointers to what was learned while building the first skill.

## Layout

| Path | What lives there | Shipped to installs? |
|---|---|---|
| `skills/<name>/` | One folder per skill: `SKILL.md`, `references/`, `assets/` | Yes, the whole folder |
| `evals/<name>/` | The skill's test prompts (`evals.json`), input fixtures, and benchmark summaries | No (tracked in git, but there's no SKILL.md, so installs skip it) |
| `workspaces/<name>-workspace/` | skill-creator test runs, grading, viewer output | No (gitignored) |
| `docs/skills/<name>.md` | Each skill's history, evidence, and open items | No |
| `docs/decisions/` | Why the repo and the skills work the way they do | No |
| `docs/failures/` | Mistakes that must not happen again, each with the check that catches it | No |
| `docs/testing-skills.md` | How to test a skill on this machine, including tool workarounds | No |
| `scripts/` | Checks and helpers (Python 3.9, standard library only) | No |

Never put eval files, test runs, or scratch files under `skills/<name>/`, because installs copy that whole folder.

## Before you finish any change

```bash
python3 scripts/check_repo.py
```

This must pass, and CI runs it on every pull request. It checks:
- skill frontmatter
- files the skills point to
- the README table and install commands
- failure and decision notes
- paths mentioned in the docs
- `evals/*/evals.json`

If you changed a skill, also run `python3 scripts/check_install_sync.py`. It shows whether the installed copies on this machine match the repo. It's local only and never fails.

## How the owner works

- **Plan first, and wait for the owner's OK.** For a new skill or a large change, write a short memo first, covering what it is, who it's for, what it's not, and what "done" means. Show it, then stop until the owner approves. They found that runs which went straight to building on guesses were the ones that went wrong. That's why `build-playbook` Stage 1 has the same gate.
- **Spending more tokens is fine if the work ends up faster and more accurate.**
- **Write skill text in plain, human language.** The owner liked the conversational tone. Explain the reason behind a rule instead of writing it in ALL CAPS.
- **Use a branch and a pull request, never `main`.** Ask before creating a branch if the owner hasn't said. Commit or push only when asked. PRs are squash-merged. Codex reviews each PR automatically.

## Rules for skills

- **Frontmatter.** These rules come from skill-creator's validator, and `check_repo.py` enforces them because PyYAML isn't installed here.
  - Allowed keys: `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`.
  - `name` is kebab-case, at most 64 characters, and matches the folder name.
  - `description` is at most 1024 characters, has no `<` or `>`, and has no `: ` inside an unquoted value (that breaks YAML).
- **The description is the trigger.** Make it specific and a little pushy: list the phrases a user would actually type.
- **Keep `SKILL.md` under 500 lines.** Put detail in `references/` files, one level deep, and say when to read each one.
- **Read every example as a skeptic.** Models copy worked examples, flaws included. See [the flawed worked example failure](docs/failures/flawed-worked-example.md).
- **Point only to files that exist.** Every `references/…` or `assets/…` path in a `SKILL.md` must exist.
- **Keep the README current.** Every skill needs a row in the README table. Install commands use `mitchelony`, never a placeholder.
- **Installs come from `main`.** `npx skills add` installs from GitHub's default branch into `~/.agents/skills/<name>`, and `~/.claude/skills/<name>` links there. A change reaches the installed copy only after its PR merges and the skill is added again. Run `check_install_sync.py` before you claim that an installed copy has a change. See [the installed copy drift failure](docs/failures/installed-copy-drift.md).

## Testing a skill

Use the skill-creator skill:
1. Put eval prompts and expectations in `evals/<name>/evals.json`.
2. Run with-skill and without-skill subagents into `workspaces/<name>-workspace/iteration-N/`.
3. Grade the runs, then open the viewer so the owner can review.
4. Record the results in `docs/skills/<name>.md`.

The tools need workarounds on this Mac's Python 3.9. Read [testing-skills.md](docs/testing-skills.md) first.

## Record what you learn

- **Add a failure note.** Do this when a mistake cost real time or reached the owner. Create `docs/failures/<slug>.md` with the sections `## Summary`, `## Root Cause`, `## Prevention`, and `## Evidence`. Under Prevention, name a check in `scripts/` or a "Manual review" point.
- **Add a decision record.** Do this when you make a choice about how the repo or a skill works. Create `docs/decisions/NNNN-<slug>.md` with the sections `## Status`, `## Context`, `## Decision`, and `## Consequences`.
- **Update the skill's history.** Do this when you change a skill. Add what changed, why, the evidence, and any open items to `docs/skills/<name>.md`.
- **Prefer a check over a rule.** If a rule can be checked by a script, add the check to `scripts/check_repo.py` rather than only writing the rule here.

## Where to start

- The skill list is in the [README](README.md).
- Each skill's background is in `docs/skills/<name>.md`, for example [build-playbook](docs/skills/build-playbook.md).
- Decisions so far are in [docs/decisions](docs/decisions/).
- Known failures are in [docs/failures](docs/failures/).
- The record of adopting this harness is in [the adoption report](docs/harness/adoption-report.md).
