# mitchel-skills

My personal agent skills for Claude Code and other agents that support `SKILL.md`.

## Install

```bash
npx skills add mitchelony/mitchel-skills
```

Install a single skill globally:

```bash
npx skills add mitchelony/mitchel-skills --skill build-playbook -g
```

## Skills

| Skill | What it does |
|---|---|
| [build-playbook](skills/build-playbook/SKILL.md) | Four-stage playbook for building with AI: write the memo, build a fast proof of concept, harden it with evals, make it memorable. |

## Working on this repo

Start with [AGENTS.md](AGENTS.md). Before finishing a change, run:

```bash
python3 scripts/check_repo.py
```
