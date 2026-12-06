# Eval table: <project name>

_Last run: <date> · Runner: `<command or skill name>` · Trials per AI row: <k>_

**Launch rule:** ship when every launch-blocking threshold passes. "Good" thresholds are the target, not the gate.

| # | Behavior that must be right | Source (memo "done" / failure type) | Example inputs | Check (code / LLM judge / human) | Launch-blocking threshold | Good threshold | Latest result | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | | | `cases/01-*.txt` | code: | ≥ 95% of k×cases | 100% | | 🔴 / 🟡 / 🟢 |
| 2 | | | | LLM judge: rubric R2 | | | | |
| 3 | | | | human: weekly spot check of 10 | | | | |

Status key: 🔴 below launch-blocking · 🟡 above launch-blocking, below good · 🟢 at or above good

## Rubrics for LLM-judged rows
**R2 — <behavior>:** PASS if <specific observable condition>. FAIL if <specific observable condition>. Output only PASS or FAIL, then one sentence of evidence.

## Failure log (from error analysis and real use)
| Date | Input | What went wrong | Failure type | Became row # |
|---|---|---|---|---|
