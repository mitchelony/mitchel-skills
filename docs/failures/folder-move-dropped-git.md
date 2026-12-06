# Moving the project folder dropped its .git directory

## Summary

When the desktop app moved the skill folder into `~/Projects/Homebase/mitchel-skills`, the `.git` directory didn't come along. The folder looked like a working copy, but `git status` failed. Branches, the remote, and history were all gone locally.

## Root Cause

The app's folder move copied visible files only. Nothing ran `git status` right after the move to confirm the repo was intact.

## Prevention

**Manual review:** after any move or copy of this folder, run `git status -sb` and `git remote -v` before editing anything. If `.git` is missing, don't run `git init`. Restore it with these steps:

1. Run `gh repo clone mitchelony/mitchel-skills <tmp> -- --no-checkout`.
2. Move `<tmp>/.git` into the folder.
3. Run `git reset` so the index matches HEAD again, then check `git status` to see local edits.

A script can't catch this, because it happens outside the repo, before any check could run.

## Evidence

The fix was used on 2026-12-06. Afterwards the folder became `~/Projects/mitchel-skills`, and `~/Projects/Homebase` was emptied.
