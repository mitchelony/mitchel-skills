# Sources

What each source contributes to the playbook. The Muse details come from interviews and press coverage, not from Meta's own documentation; treat them as an illustrative case study, not a specification.

## The case study
- **"Stop Building Claude Projects Nobody Wants. Copy Alexandr Wang Instead"** — Austin Marchese, YouTube, Nov 2026. https://youtu.be/ZAe1nZKChfE — The four-step framing (memo, fast PoC, harden, memorable), the five memo questions, the 75% timeline cut, and the "remove AI features that only work 80% of the time" lesson.
- **"Muse Went From Memo to Prototype in Two Weeks"** — StartupHub.ai, 2026. https://www.startuphub.ai/ai-news/artificial-intelligence/2026/muse-went-from-memo-to-prototype-in-two-weeks — Memo → prototype in about two weeks → about seven months of reliability work before launch.
- **Meta Muse / Alexandr Wang coverage** — Fortune, Oct 2026. https://fortune.com/2026/10/17/alexandr-wang-mark-zuckerberg-meta-superintelligence-labs-muse-wonder-ai-bet/ — Background on the project and the memo culture around it.
- **Muse interview summary** — The AI Corner. https://www.the-ai-corner.com/p/meta-muse-alexandr-wang-interview — The 100+-row launch spreadsheet (single source; not independently confirmed).

## Stage 1 — memo
- **Working Backwards** — Colin Bryar & Bill Carr (former Amazon). Overview of the PR/FAQ: https://coda.io/@colin-bryar/working-backwards-how-write-an-amazon-pr-faq · Amazon's excerpt: https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes — Narrative memos instead of slides; the launch-day press release written before building.
- **Design Docs at Google** — Malte Ubl. https://www.industrialempathy.com/posts/design-docs-at-google/ — Goals and non-goals; a non-goal is something that could reasonably be a goal but is deliberately excluded.
- **Shape Up** — Ryan Singer / Basecamp. https://basecamp.com/shapeup/1.1-chapter-02 — Appetite and the pitch format (problem, appetite, solution, rabbit holes, no-gos).

## Stage 2 — proof of concept
- **Shape Up**, chapters 3 and 5. https://basecamp.com/shapeup/1.2-chapter-03 · https://basecamp.com/shapeup/1.4-chapter-05 — Fixed time, variable scope; spotting rabbit holes before committing.
- **The Lean Startup** — Eric Ries. https://en.wikipedia.org/wiki/Lean_startup — Build-measure-learn; the MVP as the fastest route through one loop; test the riskiest assumption first.
- **The Right It** (pretotyping) — Alberto Savoia. https://www.goodreads.com/book/show/13252534 · Stanford eCorner talk: https://stvp.stanford.edu/articles/a-more-tactical-way-to-prototype — Fake door, Mechanical Turk, facade, and other ways to test demand before building.
- **Do Things that Don't Scale** — Paul Graham, 2013. https://paulgraham.com/ds.html — Manual, unscalable work as the right early move.
- **Planning fallacy** — Kahneman & Tversky. https://en.wikipedia.org/wiki/Planning_fallacy — Why estimates run long, and why to timebox.

## Stage 3 — harden
- **Define success criteria and build evaluations** — Anthropic docs. https://platform.claude.com/docs/en/test-and-evaluate/develop-tests — Measurable success criteria; test sets that mirror real use and include edge cases; graders that produce clear scores.
- **Demystifying evals for AI agents** — Anthropic Engineering. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents — Tasks, trials, graders (code, model, human); capability vs regression evals; multiple trials for nondeterministic output.
- **Your AI Product Needs Evals** — Hamel Husain. https://hamel.dev/blog/posts/evals/ · FAQ: https://hamel.dev/blog/posts/evals-faq/ — Error analysis first; domain experts read outputs; build evals from observed failure types.
- **pass@k vs pass^k** — explained in commentary on Anthropic's post, e.g. https://idlirshkurti.github.io/tutorials/agent_evals.html — Any-pass vs all-pass across trials; why consistency matters for user-facing features.

## Stage 4 — memorable
- **Badass: Making Users Awesome** — Kathy Sierra (O'Reilly, 2015). https://oreilly.com/library/view/badass-making-users/9781491919057 — The compelling context: what the user is getting better at, beyond the tool.
- **Facebook's "7 friends in 10 days"** — Chamath Palihapitiya (talks); discussion at https://andrewchen.com/my-quora-answer-to-how-do-you-find-insights-like-facebooks-7-friends-in-10-days-to-grow-your-product-faster/ and a caution that such numbers are correlations: https://mixpanel.com/blog/magic-numbers-are-an-illusion/ — The activation metric idea.
- **Contagious: Why Things Catch On** — Jonah Berger. https://knowledge.wharton.upenn.edu/article/contagious-jonah-berger-on-why-things-catch-on/ — The STEPPS sharing checklist.
- **How Superhuman Built an Engine to Find Product/Market Fit** — Rahul Vohra, First Round Review. https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit — The 40% "very disappointed" survey (from Sean Ellis) and how to segment answers to improve it.
