# A worked example taught the skill to measure the wrong thing

## Summary

The first version of `build-playbook` used a bakery profit-and-loss example in `references/memo.md`. Its "done" line was to match the profit the accountant calculates. In the bakery test, the run with the skill copied that idea into its memo and built toward it. The owner caught the flaw when reviewing the run. If the accountant already audits the books and computes the profit, why would they ask the owner how the month went? So "match the accountant" can't be the goal. The skill had taught a convenient yardstick, someone else's answer, instead of the user's real purpose.

## Root Cause

- Models copy worked examples closely, flaws and all. The example was written for clarity, not read as a skeptic would read it.
- The eval expectation had the same flaw ("matches the accountant within X%"), so grading rewarded it and the run scored 7/7.
- Nothing in the memo stage asked whether two assumptions contradicted each other.

## Prevention

- The skill now warns about the trap in Stage 1, Q4 ("measure what the user will actually *use* the output for, not a convenient yardstick"). It also adds a "read the draft as a skeptic" step, and the memo checklist has "Done measures the real purpose" and "Assumptions hang together".
- The bakery example was replaced. The new one is about Priya, a freelance developer, and her client update. Its done lines tie back to the source data.
- Eval 1 in `evals/build-playbook/evals.json` was rewritten. It now expects done criteria checked against the source data, and it expects the contradiction to be raised as a question.
- **Manual review:** before shipping any worked example, template, or eval expectation, read it as a skeptic. Ask "if this were copied verbatim into a real project, would it point at the right goal?" This can't be automated, because a script can't tell a good yardstick from a convenient one.

## Evidence

- Owner feedback on iteration 1, run `eval-bakery-pnl-new-project-with_skill-run-1`, 2026-12-06.
- The fix is in `skills/build-playbook/SKILL.md` (Stage 1, Q4 and the skeptic paragraph) and `skills/build-playbook/references/memo.md` (sections 2–4).
- Iteration 2 re-ran the bakery case. The memo then checked "done" against the Square and bank data and raised the accountant contradiction as its first open question.
