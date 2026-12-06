# README install commands used a placeholder owner

## Summary

The first README told people to run `npx skills add YOUR_GH_USERNAME/mitchel-skills`. Anyone who copied it got an error, and it was published on `main`.

## Root Cause

The README was drafted before the GitHub owner was known, and nothing checked it before the push.

## Prevention

`scripts/check_repo.py` fails on placeholder patterns in the README (`YOUR_…`, `<owner>`, `your-username`). It also checks that every `npx skills add` command names the repo from `git remote get-url origin`, and that every `--skill` names a folder in `skills/`. CI runs it on every PR.

## Evidence

- `git show db85b3a:README.md` has two placeholder commands.
- Fixed in mitchelony/mitchel-skills#1.
