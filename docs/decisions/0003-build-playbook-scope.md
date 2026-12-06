# 0003: build-playbook covers all four stages, not only new projects

## Status

Accepted, 2026-12-06.

## Context

The owner mostly reaches for the skill when starting a new project, and asked why one test case was about a meeting-notes bot. That test checked the skill's ability to pick up a project in the middle (the hardening stage). It wasn't a feature about meetings. The options were to narrow the skill to "start a project" (the memo and the proof of concept) or to keep all four stages with mid-project pickup. The owner chose: "Keep it as is".

## Decision

The skill keeps all four stages: memo, proof of concept, harden, memorable. Step 0 works out which stage a project is in and starts there. The description still triggers on starting phrases ("I want to build…", "I have an idea for…") first.

## Consequences

- The eval set keeps one case per entry point: a new project (bakery), hardening (meeting-notes bot), and activation (runner app).
- The skill is long. Stage detail lives in `references/` so the main file stays under 500 lines.
