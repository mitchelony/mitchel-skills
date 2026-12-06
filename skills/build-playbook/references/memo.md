# Stage 1 reference — the memo

## Contents
1. Running the interview
2. Question-by-question guidance
3. Worked example
4. Quality checklist
5. Variant: the launch-day press release
6. Retro-memo for a project that already exists

---

## 1. Running the interview

The goal is a memo the user recognizes as *their* thinking, written in minutes, not an essay you wrote for them.

- **Read first.** Pull whatever the conversation, README, or code already tells you, and pre-fill those answers.
- **Batch 2–3 questions per turn,** each with a proposed answer: "Who is it for? My guess: you, on Friday afternoons when the client asks for status. Right, or someone else?" Confirming a draft costs the user seconds; composing an answer costs minutes.
- **Push gently on vagueness.** "Small businesses" → "which one — can you name one owner?" "It should be accurate" → "accurate how — matching what number, within what margin?"
- **If the user isn't available** (they said "just draft it" or you're running unattended), write the memo with your best assumptions and tag every guessed line `ASSUMPTION:` so they can correct it in one pass.
- **Stop when the checklist passes,** not when every box is perfect. A memo is a steering tool, not a contract.

## 2. Question-by-question guidance

**What is it?** One sentence, verb-first or noun-first, no jargon. Test: could the named user repeat it to a friend?
- Weak: "An AI-powered platform for financial insights."
- Strong: "A Friday script that turns my week's commits and time entries into a draft status email for my client."

**Who is it for?** A real name beats a persona; a persona beats a market. Add *when* they'd use it. If there are several audiences, pick the first one; the others go under non-goals for now.

**What is it not?** Look for the most tempting expansions — the ones the user is likely to drift into — and rule them out explicitly with a reason. Three to five is plenty. Common ones: multi-user/teams, mobile, integrations beyond the first, admin dashboards, customization, "handles every edge case".

**What does done look like?** Each line should be something you could check by running the thing. Include at least one quality line (accuracy, correctness), one speed or effort line, and one "doesn't do something bad" line where relevant (doesn't post publicly, doesn't invent numbers). These lines become eval rows later, so phrase them as *given → it does → measured by*.

Watch for the **convenient-yardstick trap**: measuring against someone else's answer because it's handy. If a plan says "done = the bot flags the same issues senior reviewers flag", ask why the seniors would still need the bot if they review everything anyway. Maybe the point is to catch issues *before* review so seniors spend less time. Then "done" is fewer review rounds and less senior time per change, not agreement with the seniors. Tie each line to what the user does with the output, and check correctness against ground truth you can see (the input files, a hand count), not against a person the tool is meant to serve.

**Smallest version that proves it's possible?** Find the riskiest assumption first (see `poc.md`), then describe the thinnest slice that tests it. It should feel almost embarrassingly small.

**Core features.** Let the user list everything, then mark must-haves. A useful prompt: "If v1 could only have two of these, which two?"

**Appetite.** Ask "how much is this worth to you?" in time, not "how long will it take?" A weekend, two weeks, six weeks. The answer sets scope: when time runs out, scope shrinks, not the other way around.

**Why would someone care?** In the user's words, not features. If it's hard to say, use the press-release variant below. Also name the first moment they'd *feel* the value — that's the Stage 4 magic moment.

## 3. Worked example (abridged)

> **What it is:** A Friday script that turns my week's GitHub commits and time-tracker export into a draft update email for my client.
> **Who it's for:** Priya (me, a freelance developer), at 4pm Friday, and really for her client Marco, who reads it on his phone and needs to know what's done, what's next, and what's blocked on him.
> **Not:** invoicing (my accounting tool does that) · multiple clients in v1 · auto-sending (I always review) · a dashboard.
> **Done looks like:** drafts the email in under a minute from the two exports · every hour total ties back to the time export · every claim maps to a commit or a time entry, with nothing invented · work with no commit behind it is flagged for me to describe · I send it with two edits or fewer · Marco can tell what's blocked on him within 30 seconds.
> **Smallest version:** riskiest assumption = Marco wants this level of detail at all (a question about the need). Close second: Claude can turn terse commit messages into plain client language. PoC = write one week's update by hand-prompting Claude, send it, and ask Marco if it's what he wants.
> **Appetite:** one afternoon for the PoC, one more to harden.
> **Why care:** "Fridays stop eating an hour, and Marco stops pinging me for status." Magic moment: the first draft I'd send unchanged.

## 4. Quality checklist

- [ ] **One breath:** you can say who it's for and the one thing it does in a single sentence.
- [ ] **Real person:** "who" names a person or one sharp persona, not a market.
- [ ] **Non-goals bite:** each non-goal is something the user was actually tempted by.
- [ ] **Done is testable:** every "done" line could be checked by running the thing.
- [ ] **Done measures the real purpose:** each line ties to what the user does with the output and is checked against visible ground truth, not a convenient stand-in such as another person's answer.
- [ ] **Assumptions hang together:** no two assumptions contradict each other. If one does, it's the first question to ask, not something to build on.
- [ ] **Riskiest assumption named:** and the PoC scope tests it directly.
- [ ] **Appetite set:** a time budget exists, and the scope fits inside it.
- [ ] **Assumptions labeled:** anything guessed is marked, not presented as fact.
- [ ] **About a page:** if it's longer, the point of view probably isn't settled yet.

## 5. Variant: the launch-day press release

From Amazon's Working Backwards practice: before building, write the announcement you'd publish on launch day. It forces the customer benefit to the front. Keep it to a few sentences for small projects:

1. **Headline:** what it is and who it's for.
2. **Problem:** the pain, in the customer's words.
3. **Solution:** how it fixes that, without technical detail.
4. **Quote from a user:** what they'd say after using it.
5. **How to start:** the first step, which should be easy.

If the release is dull or confusing, the idea needs work before the code does. For bigger projects, add an FAQ answering the hardest questions a skeptic would ask (cost, why now, what could go wrong).

## 6. Retro-memo for a project that already exists

When code exists but no memo does, write one in about 10 minutes from what's there: read the README and code, draft every section, and mark gaps. Pay most attention to **non-goals** (often the project has drifted into them; listing them is how you cut scope for hardening) and **done looks like** (needed before any eval work makes sense).
