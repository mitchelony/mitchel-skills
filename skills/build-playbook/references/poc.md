# Stage 2 reference — the proof of concept

## Contents
1. PoC vs MVP
2. Finding the riskiest assumption
3. Build / plug in / fake / skip
4. Pretotypes: testing without building
5. Timeboxing
6. Building the thin slice (when Claude builds)
7. PoC log template
8. After the PoC: persevere, pivot, or stop

---

## 1. PoC vs MVP

- **Proof of concept:** answers *can this be done?* Audience: you, or a few decision-makers. Allowed to be ugly, fragile, and mostly fake around the edges.
- **Minimum viable product:** answers *is this ready for users?* In Lean Startup terms, it's the version that lets you complete one build-measure-learn loop with the least effort — not simply the smallest product you can imagine.

Do the PoC first. An MVP built on an untested core assumption is the most expensive way to find out the assumption was wrong.

## 2. Finding the riskiest assumption

List what has to be true for the project to work, then rank by *how likely it's false × how bad that would be*. Typical categories:

| Category | Example assumption | Fastest test |
|---|---|---|
| Can the AI do it? | "Claude can pull the right fields from these messy invoices" | Run 20 real examples by hand in a chat; count correct |
| Can we get the data? | "The API exposes the field we need" | Read the docs, make one call |
| Will it be fast or cheap enough? | "Under 10 seconds and 5¢ per run" | Time and price one real run |
| Will anyone want it? | "Runners will log a habit daily" | Pretotype (section 4) |
| Does it fit the workflow? | "The team will read it in Slack" | Post one manual version in the channel |

Build the PoC around the top one. If the riskiest assumption is about demand rather than feasibility, a pretotype may beat code.

## 3. Build / plug in / fake / skip

Write the list of pieces, then mark each one. This is where most time is saved.

| Piece | Decision | How |
|---|---|---|
| The core step that tests the riskiest assumption | **Build** | Real inputs, real model, real output |
| Auth, payments, email, hosting, storage | **Plug in** | Use an existing service or skip (single user, local file) |
| Data that would come from an integration | **Fake** | Export a CSV or paste a sample |
| Steps that need judgment you can't automate yet | **Fake** | Do them by hand behind the scenes |
| Settings, admin, multi-user, edge cases, polish | **Skip** | Note them in the PoC log |

Rule of thumb: if a piece isn't on the path from real input to the core output, it's plug in, fake, or skip.

**Do I need to build this at all?** Ask before writing code:
- Is there a tool that already does 80% of it?
- Is this a real problem for a named person, or the fun of being able to solve it?
- Would doing it manually for the first few users teach more?

## 4. Pretotypes: testing without building

From Alberto Savoia's *The Right It*: "make sure you're building the right it before you build it right." Useful when the riskiest assumption is about demand.

| Pretotype | What you do | Tests |
|---|---|---|
| **Fake door** | A button, landing page, or ad for a feature that doesn't exist yet; measure clicks or sign-ups | Interest |
| **Mechanical Turk / Wizard of Oz** | A human secretly does what the AI or automation will do | Whether the output is valued, before automating |
| **Concierge** | Deliver the result manually and openly for 3–5 people | Value and workflow fit |
| **Facade** | Front end only; requests are handled by hand behind it | Real usage pattern |
| **Demo video** | Show the product working (mocked) and share it | Whether people want it, and what they ask |

Be honest in fake doors: say "coming soon, join the list" once someone clicks. Never fake something where a false promise could hurt someone (health, money, safety).

## 5. Timeboxing

- **Set the appetite, not an estimate.** Shape Up flips the question from "how long will this take?" to "how much time is this worth?" Time is fixed; scope flexes.
- **Cut the instinctive estimate hard.** Estimates run long — the planning fallacy is well documented — so taking the gut number and cutting it sharply (by as much as 75%) usually still leaves enough time for a PoC. Eight days becomes two; eight hours becomes two.
- **When time runs out, cut scope.** Drop the least-essential piece and finish what proves the assumption. Extending the deadline is a decision to make out loud, not by default.
- **Watch for rabbit holes:** unknowns that could blow the timebox (a new API, an unfamiliar format, auth). Spike them first, or design around them.

## 6. Building the thin slice (when Claude builds)

1. Wire real input → the core step → real output with the simplest possible code: one file is fine.
2. Hardcode config, paths, and prompts; inline sample data.
3. Run it on real examples and look at the outputs together with the user.
4. Don't add test suites, CI, abstractions, or error handling beyond what's needed to see whether it works. Those belong in Stage 3, once you know it's worth keeping.
5. Say what's faked or hardcoded, in the code (comments) and in the PoC log.

## 7. PoC log template

```markdown
# PoC log: <project>
- **Date / time spent:** <...> (appetite was <...>)
- **Riskiest assumption:** <...>
- **What we built:** <thin slice, one or two lines>
- **Faked / hardcoded / skipped:** <...>
- **Result:** <confirmed | refuted | partly — with evidence, e.g. "17/20 categorized correctly">
- **Surprises:** <...>
- **Memo changes:** <what changed in the point of view, if anything>
- **Decision:** persevere → Stage 3 | pivot → revise memo | stop
```

## 8. After the PoC: persevere, pivot, or stop

- **Confirmed:** move to Stage 3. Keep the PoC code if it's a reasonable base; otherwise rebuild the core cleanly with what you learned.
- **Partly:** narrow the scope to the part that worked and update the memo.
- **Refuted:** that's a cheap, successful outcome. Revise the memo (a different user, a narrower job, a different approach) or stop.
