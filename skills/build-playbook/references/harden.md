# Stage 3 reference — hardening with evals

## Contents
1. What an eval is
2. Error analysis: look before you test
3. The eval table
4. Choosing a check for each row
5. Trials and nondeterminism
6. Building the runner
7. Thresholds and the launch rule
8. Reliability math
9. After launch

---

## 1. What an eval is

An eval is a test for one behavior: give the system an input, then check the output against a rule. Anthropic's terms are useful: a **task** is one test case; each attempt at it is a **trial**; a **grader** scores the result. Because AI output varies between runs, one trial tells you little — run several.

Two kinds are worth keeping apart:
- **Capability evals** — things it can't do reliably yet. These start with low pass rates; that's expected.
- **Regression evals** — things it already does well. Once a capability eval passes consistently, it graduates into the regression suite so it stays fixed.

## 2. Error analysis: look before you test

Writing tests from imagination usually tests the wrong things. Instead (as Hamel Husain and others recommend):

1. Collect 20–50 realistic inputs — real data where possible, including messy and edge cases.
2. Run them through the current system and save every output.
3. Read every output. For each bad one, write a one-line note on what went wrong.
4. Group the notes into failure types ("misses implicit action items", "wrong owner when two people share a first name", "invents due dates").
5. Count each type. The most common and most damaging types become eval rows first.

Whoever knows the domain best should do or review this — that's often the user, not the developer. Repeat a lighter version (read 20 outputs) after every significant change.

## 3. The eval table

Use `assets/eval-table-template.md`. Columns:

| Column | Meaning |
|---|---|
| Behavior | One specific thing that must be right, phrased so pass/fail is clear |
| Source | Memo "done looks like" line, or a failure type from error analysis |
| Example inputs | The test cases for this row — files or inline; 3–10 per row to start |
| Check | Code check, LLM judge (with rubric), or human |
| Launch-blocking threshold | Below this, you don't ship |
| Good threshold | The target; above it, stop optimizing this row |
| Latest result / status | Filled in by the runner |

**How many rows?** 5–10 for a personal tool; 15–30 for a team tool; for something with real stakes (money, health, many users), keep going — Muse used 100+. Rows should cover: the core job, the most common failure types, one or two "must never" behaviors (posting publicly, inventing numbers, leaking data), and speed or cost if those matter.

## 4. Choosing a check for each row

Prefer them in this order — cheaper and more deterministic first:

1. **Code checks:** exact match, contains / doesn't contain, regex, JSON schema, numeric tolerance ("total within 1% of expected"), set comparison ("found exactly these 4 action items"), runs-without-error. Fast, free, repeatable.
2. **LLM judge:** for subjective qualities (tone, faithfulness, usefulness). Keep it reliable:
   - Judge **one behavior per call**, with a **binary PASS/FAIL** rubric that names specific observable conditions.
   - Give the judge the input, the output, and (if you have it) a reference answer.
   - Ask for the verdict plus one sentence of evidence.
   - Check the judge itself: hand-label 20–30 outputs and confirm the judge agrees with you on most of them before trusting it.
3. **Human check:** a scheduled spot-check (e.g. 10 random outputs a week) for whatever can't be automated yet.

Rubric pattern:
```
You are checking one behavior: <behavior>.
PASS if: <observable condition(s)>.
FAIL if: <observable condition(s)>.
Input: <...>
Output: <...>
Reference (may be empty): <...>
Reply with PASS or FAIL on the first line, then one sentence citing the evidence.
```

## 5. Trials and nondeterminism

Run each AI-driven case k times (3–5 is a practical start). Report two numbers:
- **Any-pass (pass@k):** at least one of k trials passed. Fine when users can retry.
- **All-pass (pass^k):** every trial passed. This is what matters when reliability *is* the product — most user-facing features.

If any-pass is rising but all-pass is flat, the system is getting more capable but not more reliable.

## 6. Building the runner

The runner can be a script or a Claude skill; what matters is that one command runs every row and writes a report. Minimal shape (Python):

```python
# evals/run_evals.py — run every case k times, apply its check, write a report
import json, pathlib, statistics
from datetime import date
from app import run            # the thing under test: input -> output
from checks import CHECKS      # row_id -> function(input, output, expected) -> (passed: bool, evidence: str)

K = 3
cases = json.loads(pathlib.Path("evals/cases.json").read_text())  # [{row, id, input, expected}]
results = {}
for case in cases:
    trials = []
    for _ in range(K):
        out = run(case["input"])
        ok, why = CHECKS[case["row"]](case["input"], out, case.get("expected"))
        trials.append({"ok": ok, "why": why})
    results.setdefault(case["row"], []).append({"case": case["id"], "trials": trials})

lines = [f"# Eval report {date.today()} (k={K})", "", "| Row | Cases | All-pass rate | Any-pass rate | Failures |", "|---|---|---|---|---|"]
for row, rs in results.items():
    all_pass = statistics.mean(all(t["ok"] for t in r["trials"]) for r in rs)
    any_pass = statistics.mean(any(t["ok"] for t in r["trials"]) for r in rs)
    fails = "; ".join(f'{r["case"]}: {t["why"]}' for r in rs for t in r["trials"] if not t["ok"])[:300]
    lines.append(f"| {row} | {len(rs)} | {all_pass:.0%} | {any_pass:.0%} | {fails} |")
pathlib.Path("evals/report.md").write_text("\n".join(lines))
```

Adapt it to the project's language and structure. If outputs are expensive, cache them per trial so you can re-grade without re-running. To make it a Claude skill instead, the skill reads the eval table, runs each case, applies the checks (using a subagent as the LLM judge), and writes the same report.

## 7. Thresholds and the launch rule

Give every row two thresholds:
- **Launch-blocking:** the minimum to ship. Set it from the cost of failure: a "must never" behavior (posting private data publicly) is 100%; a nice-to-have formatting row might be 80%.
- **Good:** the target. Once a row is there, stop polishing it and move on.

**Launch rule:** every launch-blocking threshold passes → ship. Waiting for every row to be "good" is how projects never launch. You won't catch everything before launch anyway, so it's better to ship at "good, not perfect" and learn from real use.

If a feature can't reach its launch-blocking threshold within the appetite, **remove the feature** rather than shipping it unreliable (see the math below).

## 8. Reliability math

For a per-run success rate p, the chance a user doing n runs sees **no** failure is pⁿ.

| p (per run) | 5 runs, no failure | 10 runs | 20 runs |
|---|---|---|---|
| 80% | 33% | 11% | 1% |
| 90% | 59% | 35% | 12% |
| 95% | 77% | 60% | 36% |
| 99% | 95% | 90% | 82% |

To set a threshold: if a typical user does n runs and you want a share T of users to see zero failures, you need p ≥ T^(1/n). Example: 90% of weekly users flawless across 10 runs → p ≥ 0.9^(1/10) ≈ 98.9%.

This is why a feature that works 80% of the time is often worse than no feature: almost every regular user hits a failure, and one bad experience can cost trust in the whole product.

## 9. After launch

- Log real inputs and outputs (with consent and privacy in mind).
- Do a short error analysis on real traffic weekly at first.
- Every surprise — a new use, a new failure — becomes a row with cases.
- Rerun the full table before every change ships; regressions are common when fixing prompts.
