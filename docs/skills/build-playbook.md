# build-playbook: history, evidence, open items

The skill's text is in [SKILL.md](../../skills/build-playbook/SKILL.md). This page records why it looks the way it does, so the next change starts from what was already learned.

## What it is

A four-stage playbook for building with AI:

1. **Memo:** what it is, who it's for, what it's not, and what "done" means. Then stop for the owner's OK.
2. **Proof of concept:** test the riskiest assumption fast.
3. **Harden:** use error analysis and an eval table with launch-blocking thresholds.
4. **Memorable:** a short path to the magic moment, and a result worth sharing.

Step 0 works out which stage a project is in. The owner uses it mainly when starting new projects. See [decision 0003](../decisions/0003-build-playbook-scope.md) for why it still covers all four stages.

## Origin (2026-12-06)

- **The seed.** The four-step framing comes from Austin Marchese's video "Stop Building Claude Projects Nobody Wants. Copy Alexandr Wang Instead" (https://youtu.be/ZAe1nZKChfE). It's about how Alexandr Wang's team at Meta built Muse: a memo, then a prototype in about two weeks, about seven months of eval-driven hardening, and a launch designed for sharing. The transcript was read from YouTube's transcript panel, because the timedtext endpoint returned an empty body. It isn't stored here, for copyright reasons.
- **The research.** The owner asked to "augment and improve with any backed resource". Each stage is backed by established practice:
  - Memo: Amazon's Working Backwards PR/FAQ, Google design docs (non-goals), and Shape Up (appetite).
  - Proof of concept: Lean Startup (riskiest assumption first), Savoia's pretotyping, Paul Graham's "Do Things that Don't Scale", and the planning fallacy.
  - Harden: Hamel Husain's error analysis, Anthropic's eval docs, and pass@k vs pass^k.
  - Memorable: Kathy Sierra's compelling context, "7 friends in 10 days" activation, Berger's STEPPS, and the Sean Ellis/Superhuman 40% survey.

  Every link is in [sources.md](../../skills/build-playbook/references/sources.md). Details about Muse come from single sources such as interviews, and are flagged as such there.
- **Built with skill-creator.** The workflow was: draft, run evals with and without the skill, have the owner review in the viewer, then revise.

## Design choices that matter

- **Interview with draft answers.** The skill asks 2–3 questions at a time, each with a proposed answer, because reacting is faster than composing. Anything guessed is labeled `ASSUMPTION:`.
- **The convenient-yardstick trap.** "Done" must measure what the user actually *uses* the output for, checked against ground truth they can see, not against someone else's answer. This was added after the owner's review. See [failure: flawed worked example](../failures/flawed-worked-example.md).
- **Read the draft as a skeptic.** If two assumptions contradict each other, that contradiction becomes the first question, and nothing that depends on it goes into "done".
- **The memo gate.** Stop after the memo, even after "just build it". See [decision 0002](../decisions/0002-build-playbook-memo-gate.md).
- **Reliability math.** The skill shows the numbers: a feature that's right 80% of the time fails at least once for 67% of users within 5 uses (1 − 0.8⁵). The per-run threshold is T^(1/n).
- **Only point to files that exist.** A test run once listed files it never created. The rule is now in the skill's "How to work" section and in `scripts/check_repo.py`.
- **Tone.** Plain and conversational. The owner said they "loved the language of the prompt, very human-like". Keep it that way.

## Test history

Eval definitions are in `evals/build-playbook/evals.json`, with the fixture in `evals/build-playbook/inputs/`. The raw runs live in `workspaces/build-playbook-workspace/`, which is gitignored and only on the owner's Mac.

### Iteration 1 (2026-12-06): three cases, with the skill vs without

| Case | With skill | Without skill | Time with / without |
|---|---|---|---|
| Bakery P&L, new project | 7/7 | 4/7 | 300 s / 845 s |
| Meeting-notes bot, hardening | 8/8 | 7/8 | 255 s / 992 s |
| Runner app, activation | 7/7 | 6/7 | 247 s / 120 s |
| **Overall** | **100%** | **77%** | **268 s / 652 s on average** |

Token use was about the same (≈177k vs ≈176k on average). The summary is in [iteration-1-benchmark.md](../../evals/build-playbook/results/iteration-1-benchmark.md). The with-skill meeting-notes run hit a usage limit (HTTP 429) and was resumed, so its timing covers only the resumed half.

Without the skill, runs failed by:
- skipping the memo, done criteria, and riskiest assumption on the bakery case
- having no launch-blocking vs target thresholds on the meeting-notes case
- not addressing shareability on the runner case

**Owner's review, paraphrased except where quoted:**
- The memos were the highlight ("I love the memos").
- Cutting the time to about a third was "huge".
- More tokens are fine if the work is faster and more accurate.
- Both baselines went "straight to building", which they called "definitely how you get sometimes".
- **The catch:** the bakery memo aimed to match the accountant's profit figure. But if the accountant already audits the books, matching them isn't the goal. This led to the yardstick fix.

### Iteration 2 (2026-12-06): bakery case only, after the yardstick fix

The memo now checked "done" against the Square and bank data, and made the accountant contradiction its first open question ("What is your accountant actually asking for?"). This run came before the memo gate existed, so it still went on to build a script in the same turn.

## Changes

| Date | Change | Where |
|---|---|---|
| 2026-12-06 | First version | `db85b3a` |
| 2026-12-06 | Yardstick trap, skeptic read, new worked example (Priya) | before the first commit, from the owner's review |
| 2026-12-06 | Stop after the memo and wait for the owner's OK; fix README placeholders | mitchelony/mitchel-skills#1 (`e507003`) |

## Open items

- **Re-run eval 1 with the memo gate.** Eval 1 now expects the stop, and no run has confirmed it yet.
- **Description optimization hasn't been run.** skill-creator's trigger-tuning loop needs the `claude` CLI, which isn't installed here. Do this before adding more skills that might compete for the same triggers.
- **Refresh the installed copy.** Run `npx skills add mitchelony/mitchel-skills --skill build-playbook -g` now that #1 is merged, then run `python3 scripts/check_install_sync.py`.
- **Re-run all three cases with the revised eval 1.** The current numbers come from the older expectation that rewarded the yardstick flaw.
