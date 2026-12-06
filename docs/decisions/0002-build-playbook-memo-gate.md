# 0002: build-playbook stops after the memo and waits for the owner's OK

## Status

Accepted, 2026-12-06. Merged in mitchelony/mitchel-skills#1. Not yet re-tested with an eval run.

## Context

In the first benchmark, every run without the skill went straight to building on its own guesses. The owner's review of those runs was "straight to building, lol". The runs with the skill wrote a memo first, finished in about a third of the time, and the owner liked them. But even with the skill, Stage 1 then carried on and built the proof of concept in the same turn, so a flawed assumption in the memo (see [flawed-worked-example](../failures/flawed-worked-example.md)) went straight into code. The owner asked for a hard stop: "wait for my OK".

## Decision

Stage 1 ends by showing the memo, the open questions with proposed answers, and the proof of concept that would come next. Then it ends the turn. It builds without waiting only if the user explicitly says to skip the memo or approves it. "Get started" and "just build it" do not count as approval. The stage table's gate reads "The user explicitly OKs it (stop and wait)".

## Consequences

- A wrong assumption costs a one-line correction instead of a rebuild.
- One more round trip before any code appears. The owner accepted that trade, saying "I don't mind using more tokens if the work is faster and more accurate".
- Eval 1 in `evals/build-playbook/evals.json` now expects the stop. The next benchmark run should confirm the skill honors it.
