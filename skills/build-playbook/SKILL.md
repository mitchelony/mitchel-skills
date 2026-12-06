---
name: build-playbook
description: A four-stage playbook for building anything with AI — write the memo, build a proof of concept fast, harden it with evals, make it memorable. Use this whenever the user is starting, scoping, planning, prototyping, testing, or launching something they're building — an app, product, feature, automation, agent, Claude skill, internal tool, or side project — even if they only say "I want to build…", "I have an idea for…", "help me scope this", "where do I start", "is this ready to ship?", "it works when I demo it but breaks", "how do I test my AI feature", or "people sign up but don't come back". Also use it to pick up a project midway — it works out which stage the project is in and runs that stage.
---

# Build Playbook

Four stages, each answering one question and leaving behind an artifact the next stage depends on. The sequence comes from how Alexandr Wang's team built Meta's Muse (memo → two-week prototype → months of eval-driven hardening → designed-for-sharing launch), reinforced with practices that have held up elsewhere: Amazon's Working Backwards memos, Basecamp's Shape Up, Lean Startup, pretotyping, the LLM-evals literature, and activation/product-market-fit research. Sources are in `references/sources.md`.

| Stage | Question it answers | Artifact | Move on when… |
|---|---|---|---|
| 1. Memo | What is it, for whom, and what is it *not*? | `docs/memo.md` | The user explicitly OKs it (stop and wait), and it has one clear point of view |
| 2. Proof of concept | Can this be done? | Working prototype + `docs/poc-log.md` | The riskiest assumption is answered (yes or no) |
| 3. Harden | Does it work *every* time on what matters? | `evals/eval-table.md` + a runner + a report | Every launch-blocking row passes |
| 4. Memorable | Why would anyone care, and how fast do they feel it? | `docs/magic-plan.md` | The path to the first "wow" is short and the result is worth showing someone |

If the project already keeps docs somewhere else, follow its convention instead of these paths.

## Step 0 — Work out where the project is

Look before asking: is there a written purpose (memo, README goals, spec)? Does anything run? Are there tests or evals? Are there users? Then place the project:

- **No written purpose** → Stage 1, even if code exists. Hardening and memorability both depend on knowing what "done" means, so a 10-minute retro-memo pays for itself.
- **Purpose but nothing works end-to-end** → Stage 2.
- **Works when you try it, but not reliably** → Stage 3.
- **Works reliably, but people don't use it, return to it, or share it** → Stage 4.

Tell the user which stage you're starting in and why, in a sentence or two. Don't drag them back through stages they've done — but if the current stage needs something an earlier stage should have produced (e.g. hardening with no definition of done), backfill just that piece.

Match rigor to stakes. A weekend script gets a half-page memo and five eval rows; something thousands of people will rely on gets more of everything. Say which level you're aiming for.

## Stage 1 — Write the memo

A memo is a one-page statement of what you're building and why, written before building. Wang wrote one before Muse got the green light; Amazon runs its biggest decisions through written narratives and "working backwards" press releases. It works like entering a destination into GPS: a few minutes deciding where you're going saves hours of driving in circles, and it's the main defense against the "more" trap, where every idea gets added until the thing is a Frankenstein only its builder can use.

**Interview the user to fill it in.** Ask 2–3 questions at a time, and for each one offer a draft answer they can accept or correct — reacting is much easier than composing from scratch. Don't invent facts about their users or business; where you must assume, label it as an assumption in the memo.

The questions (1–5 are the core; 6–8 are additions that make later stages easier):

1. **What is it?** One plain sentence. If it needs an "and", it may be two projects.
2. **Who is it for?** Name a real person if at all possible, plus the moment they'd reach for it. A real person turns abstract debates into concrete calls ("would Maria use this?").
3. **What is it not?** Non-goals: things that *could* reasonably be goals but are deliberately excluded. "Doesn't crash" isn't a non-goal; "won't support teams in v1" is.
4. **What does done look like?** Observable, checkable statements ("given a week of commits and time entries, drafts the client update in under a minute, and every hour total ties back to the time export"). These become the eval rows in Stage 3, so make them testable. Measure what the user will actually *use* the output for, not a convenient yardstick that happens to be available. A common trap is judging the output against someone else's answer (an expert's figures, an existing report). If that answer were available and good enough, the user wouldn't need the tool. When the obvious yardstick comes from someone who already has the answer, ask why the user needs this at all; the answer usually changes what "done" means.
5. **What's the smallest version that proves it's possible?** This is the proof-of-concept scope. Name the riskiest assumption it tests.
6. **Core features** — list them, then mark which are must-haves for v1. Most aren't.
7. **Appetite** — how much time is this *worth* (not how long will it take)? A fixed time budget with flexible scope, as in Shape Up.
8. **Why would someone care?** The headline benefit in the user's own words, and the first moment they'd feel it. If this is hard to answer, try writing a three-sentence press release from launch day.

**Before saving, read the draft as a skeptic.** Do "who it's for" and "why would someone care" explain why this needs to exist? Do any two assumptions contradict each other (if someone already does this work properly, why are they asking the user)? A contradiction usually means the real need isn't understood yet. Make it the first question to the user, and keep anything that depends on it out of the "done" list until it's answered. Assumptions the whole plan rests on are questions, not facts.

Fill in `assets/memo-template.md`, keep it to about a page, and save it in the project. Before calling it done, run the quality checks in `references/memo.md` — chiefly: can you say who it's for and the one thing it does in a single breath?

**Then stop and wait for the user's OK before building anything**, even if they said "get started" or "just build it". Show the memo, the open questions (with your proposed answers), and the proof-of-concept you'd build next, then end your turn. A memo takes seconds to change and code doesn't, and building on unconfirmed assumptions is the exact failure this stage exists to prevent. Go straight to building only if the user explicitly says to skip the memo or approves it.

## Stage 2 — Build the proof of concept fast

A proof of concept (PoC) answers "can this be done?" An MVP answers "is this ready for users?" The PoC comes first. Most people stall here by overthinking; building is what produces information. Wang's team had a working prototype in front of Meta's board within one to two weeks, and many decisions in the final product were already present in it.

1. **Name the riskiest assumption** — the one that kills the project if it's false. It's often about the need ("this is what they actually want to know") rather than the technology. Build only what tests it.
2. **Decide what not to build.** List the pieces and mark each *build / plug in / fake / skip*. Plug in existing services (auth, payments, hosting), hardcode config, fake non-critical steps — even with a human doing it by hand behind the scenes. Doing things that don't scale is the point at this stage.
3. **Ask whether to build at all.** Could a pretotype (a fake "buy" button, a demo video, doing it manually for three people) answer the question without code? Is this a real problem, or the thrill of being able to solve it?
4. **Timebox hard.** Take the instinctive estimate and cut it sharply (by as much as 75%); estimates almost always run long anyway. When you hit the time limit, cut scope — don't extend time.
5. **Hold one point of view.** When a new feature tempts, check it against the memo's non-goals.

When you're the one building: get the thinnest end-to-end slice working first (real input → the core step → real output) before any polish; fake or hardcode everything off that path; skip infrastructure that doesn't help prove the assumption; and say clearly what's faked. Finish with a short PoC log — assumption tested, result, what's faked, surprises — and update the memo if the point of view changed. Details, a pretotype menu, and the log template are in `references/poc.md`.

## Stage 3 — Harden it

"It worked when I tried it" and "it works every time" are different things. AI makes the gap wider: the same input can give different outputs, and users don't care why something failed — one bad experience and they decide it's junk. Muse went from a prototype that sometimes worked to launch through about seven months of hardening driven by a spreadsheet of 100+ required behaviors, each with its own eval and pass thresholds. Scale that down to the cost of an error in your project.

1. **Cut scope first.** Every feature you keep is something you have to make reliable.
2. **Look at real outputs before writing tests.** Run the thing on 20–50 realistic inputs, read every output, write down what went wrong, and group the failures into types. This "error analysis" tells you which rows matter; guessing usually tests the wrong things.
3. **Build the eval table** (`assets/eval-table-template.md`): one row per behavior that must be right. Rows come from the memo's "done looks like" plus the failure types you found. Start with 5–10. Each row gets example inputs, a way to check it, a **launch-blocking** threshold, and a **good** threshold.
4. **Automate the checks.** Prefer plain code checks (exact match, regex, schema, a known value); use an LLM judge with a tight pass/fail rubric for subjective rows; keep a human check for whatever's left. Build a runner — a script or a Claude skill — that runs every row, runs AI-driven rows several times (outputs vary), and writes a pass/fail report per row.
5. **Fix the red rows, rerun everything.** Rerunning all rows catches fixes that break something else.
6. **Launch rule:** all launch-blocking rows pass → good enough → ship. Then watch real use, because people will do things you never tested (Muse users invented uses Meta hadn't planned for). Each surprise becomes a new row.

**Reliability math worth showing the user.** A feature that's right 80% of the time fails at least once for 67% of people who use it five times (1 − 0.8⁵). That's often worse than not having the feature — so cut it or make it reliable. To set a threshold: if a typical user does *n* runs and you want a share *T* of users to see zero failures, per-run success needs to be at least T^(1/n). Grader choices, an LLM-judge rubric pattern, a runner skeleton, and more are in `references/harden.md`.

## Stage 4 — Make it memorable

Being good isn't enough anymore; there's a new AI tool every day. Nobody cares about what you built by default — they care what it does for *them*. Wang's team kept coming back to "why would someone care?" and designed for two things: getting people to a wow moment as early as possible, and making the result worth sharing. Reliable gets something used; memorable gets it shared.

1. **Answer "why would someone care?"** in terms of the user's life, not the feature list: what does it make them better at, or free them from?
2. **Find the magic moment** — the single most valuable, distinctive thing the product does — and count the steps from first contact to reaching it. Then cut steps: sensible defaults, sample data, a pre-filled first run, sign-up later, profile questions only when needed.
3. **Run the screenshot test.** Would someone screenshot the result and send it to a friend, a group chat, or their boss? If not, make the output itself presentable and self-explanatory.
4. **Fit it to the audience:**
   - *Just for you* — remove friction to *use* it: put it where you already work (a Claude skill, a shortcut, a scheduled job).
   - *A team or client* — the first output should land inside their existing workflow and show value with zero setup.
   - *Public users* — onboarding *is* the product. Find the early behavior that predicts people sticking around, steer new users to it, and measure it. Once there's a base of users, the "how would you feel if you could no longer use this?" survey (aim for 40%+ "very disappointed") tells you if it has product-market fit.

Save a short magic plan: the magic moment, the current step count → the target, the changes, and the share moment. Audit checklists, onboarding tactics, and a sharing checklist (STEPPS) are in `references/memorable.md`.

## How to work

- Put artifacts in the project as files; keep chat to decisions and next steps.
- Apply the method rather than explaining it. Cite a source only when it helps the user make a call.
- Be honest at the gates: if the memo has no clear point of view, or launch-blocking rows are still red, say so instead of moving on.
- End each stage by naming the next one and the single most useful next action.
- Point the user only to files you actually created. Check the list against what's on disk before you send it.

## Reference files

- `references/memo.md` — interview script, worked example, quality checklist, press-release variant, retro-memo for existing projects
- `references/poc.md` — riskiest-assumption finder, build/plug-in/fake/skip table, pretotype menu, timeboxing, PoC log template
- `references/harden.md` — error analysis, eval-table columns, graders, LLM-judge rubric, runner skeleton, thresholds, post-launch loop
- `references/memorable.md` — magic-moment and time-to-magic audit, onboarding tactics, activation metrics, screenshot test and STEPPS, product-market-fit survey
- `references/sources.md` — what each source contributes, with links
- `assets/memo-template.md`, `assets/eval-table-template.md` — fill-in templates
