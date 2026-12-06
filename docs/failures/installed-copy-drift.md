# Told the owner the installed skill had a change it didn't have

## Summary

After opening mitchelony/mitchel-skills#1 (the memo gate), the agent told the owner that their installed copy in `~/.claude/skills` already had the change. It didn't. Minutes earlier, `npx skills add mitchelony/mitchel-skills` had reinstalled `build-playbook` from `main` at commit `db85b3a`, which came before the gate. So the skill the owner actually used would have gone straight from the memo to building.

## Root Cause

- `~/.claude/skills/build-playbook` had been a plain copy the agent synced by hand. The `npx skills` install replaced it with a symlink to `~/.agents/skills/build-playbook`, which installs from GitHub's default branch and is tracked in `~/.agents/.skill-lock.json`.
- The agent reported from memory of its earlier sync instead of checking the files on disk.

## Prevention

- `scripts/check_install_sync.py` compares every skill in the repo with its installed copies and prints the commit `npx skills` installed. Run it before saying anything about what an installed copy contains.
- AGENTS.md states the rule: installs come from `main`, so a change reaches the installed copy only after its PR merges and the skill is added again.
- **Manual review:** after merging a skill change, refresh the install with `npx skills add mitchelony/mitchel-skills --skill <name> -g` and re-run the sync check.

## Evidence

- `~/.agents/.skill-lock.json` showed `build-playbook` at commit `db85b3a`, installed at 2026-12-06T07:25Z. The PR commit `241b4cd` came later, at 07:29Z.
- Running `diff` between the repo and the installed `SKILL.md` showed the missing stop-and-wait paragraph and the old stage-gate wording.
