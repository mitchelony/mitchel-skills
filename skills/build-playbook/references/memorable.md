# Stage 4 reference — making it memorable

## Contents
1. Why would someone care?
2. Finding the magic moment
3. Time-to-magic audit
4. Onboarding tactics that shorten the path
5. Activation: the behavior that predicts sticking around
6. The screenshot test and the STEPPS checklist
7. By audience
8. Checking product-market fit
9. Magic plan template

---

## 1. Why would someone care?

People don't care about your product; they care about what it does for them. Kathy Sierra frames this as the user's *compelling context*: the bigger thing they're trying to get better at (running a business, getting fit, shipping code). Before someone signs up, they're thinking about that context; after they sign up, products usually start talking about themselves — menus, settings, features — and motivation drains away.

Write one sentence: "After using this, <user> can <outcome in their life> without <pain>." If the sentence is about the product rather than the user, rewrite it.

## 2. Finding the magic moment

The magic moment (also called the "aha moment") is when the user first *feels* the value — not when they understand it. For a booking site it's the first booking; for a finance summary it's the first number that matches reality.

Ask:
- What's the single most valuable *and* distinctive thing this does?
- What does the user see, hear, or get at that instant?
- What's the minimum input needed to produce it?

## 3. Time-to-magic audit

1. List every step from first contact (link, install, invite) to the magic moment. Count clicks, fields, waits, and decisions.
2. Mark each step: **needed now** / **can wait until later** / **can be removed** / **can be done for them**.
3. Redesign so only "needed now" steps come before the magic moment.
4. Record: current steps → target steps, and current time → target time.

A useful question to ask the team: "What's the least number of steps before someone experiences the most valuable, distinctive thing — the thing that hooks them?"

## 4. Onboarding tactics that shorten the path

- **Value before sign-up:** let people try it (a demo, sample data, a guest mode) before creating an account.
- **Sample data or templates:** never start from a blank form.
- **Sensible defaults:** pre-fill what you can guess; let people change it later.
- **Ask later:** profile questions and preferences only when a feature needs them.
- **Defer integrations:** connect accounts (Strava, Google, a bank) after the first win, unless the integration *is* the win.
- **Do it for them:** run the first job automatically on something they already have.
- **Show the result, not the tool:** the first screen after setup should be the output, not a dashboard of empty panels.

## 5. Activation: the behavior that predicts sticking around

For products with users, find the early behavior that separates people who stay from people who leave. Facebook's growth team famously found that users who reached about 7 friends within 10 days were far more likely to stay, and they steered onboarding toward that.

How to find yours:
1. Split early users into those who returned (e.g. active in week 2) and those who didn't.
2. Compare what they did in their first session or first days.
3. Pick a candidate behavior ("logged 3 runs in first 7 days") and make it the onboarding target.
4. Treat it as a hypothesis: these "magic numbers" are correlations, so test whether pushing people toward the behavior actually improves retention.

With very few users, skip the statistics: talk to the handful who came back and the handful who didn't, and ask what happened.

## 6. The screenshot test and the STEPPS checklist

**Screenshot test:** would someone screenshot the result and send it to a friend, a group chat, or their boss? Things that pass are self-explanatory without context, look clean, show a clear outcome (a number, a before/after, a streak, a surprising insight), and make the sharer look good.

Jonah Berger's research on why things get shared (*Contagious*) gives a checklist — STEPPS:
- **Social currency:** does sharing it make the person look good, smart, or in the know?
- **Triggers:** is there something in daily life that reminds people of it?
- **Emotion:** does it cause a high-energy feeling (awe, excitement, amusement) rather than a flat one?
- **Public:** is using it visible to others?
- **Practical value:** is it useful enough that people pass it on to help others?
- **Stories:** is the value wrapped in something people would retell?

You don't need all six. One or two strong ones is usually enough.

## 7. By audience

| Audience | What "memorable" means | First moves |
|---|---|---|
| Just you | You actually use it instead of forgetting it exists | Put it where you already work (a Claude skill, a keyboard shortcut, a scheduled job, a Slack command); remove every setup step |
| Team or client | It shows value inside their existing workflow on day one | Deliver the first output where they already look (Slack, email, their doc); zero setup for them; a result they'd forward to their boss |
| Public users | They hit the magic moment in the first session and tell someone | Onboarding audit, activation metric, shareable output, a short loop of talking to users |

## 8. Checking product-market fit

Once you have at least a few dozen active users, ask: **"How would you feel if you could no longer use <product>?"** — Very disappointed / Somewhat disappointed / Not disappointed. Sean Ellis's benchmark, which Rahul Vohra used to build Superhuman's "product-market fit engine", is that products that struggle to grow almost always have fewer than 40% "very disappointed".

To raise the number, Vohra's approach is to:
- study what the "very disappointed" users love, and protect and amplify it;
- pay attention to the "somewhat disappointed" users for whom that main benefit resonates, and fix what holds them back;
- largely set aside the "not disappointed" users, who aren't the target.

## 9. Magic plan template

```markdown
# Magic plan: <project>
- **Who cares, and why (one sentence about their life):** <...>
- **Magic moment:** <what they see or get, and when>
- **Path today:** <n steps, ~time> → **target:** <n steps, ~time>
- **Changes, in order:**
  1. <remove / defer / pre-fill / do-for-them ...>
- **Share moment:** <what's screenshot-worthy, and which STEPPS it uses>
- **Measure:** <activation behavior + target, or for personal tools: "used it N times in the next month">
```
