# skill-creator's validator can't run here, and a YAML hazard slipped in

## Summary

skill-creator's `quick_validate.py` imports PyYAML, which isn't installed with this Mac's Python 3.9, so the validator never ran. A hand check then found that the skill's `description` had a `: ` inside an unquoted value. Real YAML parsers reject that ("mapping values are not allowed here"), so some agents would have failed to load the skill at all.

## Root Cause

- The validator depended on a library the machine doesn't have, so it failed silently in practice: no one runs a tool that errors on import.
- Long, pushy descriptions naturally pick up phrases like `Use it for: …`.

## Prevention

`scripts/check_repo.py` re-implements skill-creator's frontmatter rules using only the standard library:
- the allowed keys
- kebab-case `name` that matches its folder
- `description` of at most 1024 characters, with no angle brackets
- no `: ` or ` #` inside unquoted values

It runs locally and in CI.

## Evidence

- `python3 -m scripts.quick_validate` failed with `ModuleNotFoundError: No module named 'yaml'` on 2026-12-06.
- The description in `skills/build-playbook/SKILL.md` was reworded to remove the colon.
