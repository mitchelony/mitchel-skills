# Testing a skill on this machine

How to run skill-creator's test loop here, with the workarounds learned building `build-playbook`. The machine runs macOS with the system Python 3.9.6 and no PyYAML. The `claude` CLI isn't installed.

## Where skill-creator lives

It's a plugin skill, and its folder path includes session IDs that change. Find it and keep it in `SC`:

```bash
SC="$(dirname "$(find ~/Library/Application\ Support/Claude -path '*/skill-creator/SKILL.md' 2>/dev/null | head -1)")"
```

Run its scripts from inside that folder as modules, for example `python3 -m scripts.aggregate_benchmark …`.

## The loop

1. **Write evals.** Add prompts and expectations to `evals/<name>/evals.json`. Each eval needs an `id`, a `name`, a `prompt`, `expectations`, and `files` (repo-relative paths to fixtures in `evals/<name>/inputs/`). Write prompts the way the owner talks: lowercase, a bit messy, with real details.
2. **Read every expectation as a skeptic.** An expectation that rewards a flaw makes the flaw score as a pass. See [failure: flawed worked example](failures/flawed-worked-example.md).
3. **Run.** For each eval, run one subagent with the skill and one without (the baseline), into this layout:
   ```
   workspaces/<name>-workspace/iteration-N/
     eval-<eval-name>/
       eval_metadata.json          # {eval_id, eval_name, prompt, assertions}
       with_skill/
         eval_metadata.json        # copy, or the viewer shows "(No prompt found)"
         run-1/outputs/…  run-1/grading.json  run-1/timing.json
       without_skill/  (same)
   ```
   Start the with-skill and baseline runs together, so they're timed under the same conditions.
4. **Grade.** Write `grading.json` with `expectations: [{text, passed, evidence}]`. Write plain code checks where possible.
5. **Aggregate**, then open the viewer for the owner (see the gotchas below). The owner leaves notes per run, which the viewer saves as `feedback.json`.
6. **Record.** Add scores, timings, the owner's feedback, and what changed to `docs/skills/<name>.md`. Copy `benchmark.md` to `evals/<name>/results/`. Add a failure note if the review found a mistake the skill taught.

## Gotchas

| Problem | Fix |
|---|---|
| `quick_validate.py` fails with `No module named 'yaml'` | Run `python3 scripts/check_repo.py` instead. It enforces the same frontmatter rules with the standard library. |
| `generate_review.py` raises `TypeError` (a `str \| None` hint on Python 3.9) | `python3 scripts/run_py39.py "$SC/eval-viewer/generate_review.py" <iteration-dir> --skill-name <name> --benchmark <iteration-dir>/benchmark.json --port 3117` |
| `aggregate_benchmark` finds no runs | It expects `eval-*/<config>/run-N/grading.json`. Put each run's outputs under `run-1/`. |
| Benchmark shows 0 tokens and 0 time | A `timing` key in `grading.json` overrides `timing.json`. Keep timing only in `timing.json`. |
| Viewer says "(No prompt found)" | Copy `eval_metadata.json` into each `with_skill/` and `without_skill/` folder. |
| Viewer hides files in nested output folders | Flatten them for review: a nested `a/b.md` becomes `a__b.md`. |
| A subagent stops with HTTP 429 (usage limit) | Resume the same agent with SendMessage rather than restarting. Note that its timing then covers only the resumed half. |
| Description optimization (`run_loop`) won't start | It needs the `claude` CLI. It hasn't been run yet. |

## After a skill change merges

Refresh the installed copy, then confirm it matches the repo:

```bash
npx skills add mitchelony/mitchel-skills --skill <name> -g
```

```bash
python3 scripts/check_install_sync.py
```
