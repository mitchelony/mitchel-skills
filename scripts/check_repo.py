#!/usr/bin/env python3
"""Repository checks for mitchel-skills. Run before finishing any change:

    python3 scripts/check_repo.py

CI runs the same command on every pull request. Standard library only, and
compatible with Python 3.9 (the system Python on the owner's Mac), so do not
use match statements or `X | Y` type unions at runtime.

Each check protects a rule in AGENTS.md. When a check fails, the message names
the file and the rule.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
FALLBACK_SOURCE = "mitchelony/mitchel-skills"

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
MAX_SKILL_LINES = 500
# Files that belong in workspaces/ or evals/, never in an installed skill folder.
RUN_ARTIFACTS = {"evals.json", "grading.json", "benchmark.json", "benchmark.md",
                 "feedback.json", "timing.json", "eval_metadata.json"}
PLACEHOLDERS = re.compile(r"YOUR_[A-Z_]+|<owner>|<user(name)?>|your-username|OWNER/REPO", re.I)
FAILURE_SECTIONS = ["Summary", "Root Cause", "Prevention", "Evidence"]
DECISION_SECTIONS = ["Status", "Context", "Decision", "Consequences"]
# Repo paths mentioned in docs must exist. workspaces/ is gitignored, so it is not checked.
PATH_TOKEN = re.compile(r"(?<![\w/.~-])((?:docs|scripts|evals|skills|\.github)/[A-Za-z0-9_.\-/]*[A-Za-z0-9_\-/])")

errors: list[str] = []


def err(path: Path, msg: str) -> None:
    try:
        shown = path.relative_to(ROOT)
    except ValueError:
        shown = path
    errors.append(f"{shown}: {msg}")


# ---------- frontmatter ----------

def parse_frontmatter(text: str, path: Path) -> dict | None:
    """Parse the simple YAML subset skills use, flagging what real YAML would reject."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(path, "no YAML frontmatter (file must start with --- and close with ---)")
        return None
    data: dict = {}
    key = None
    for raw in m.group(1).split("\n"):
        if not raw.strip():
            continue
        if raw[0] in " \t":
            if key is None:
                err(path, f"frontmatter line is indented but belongs to no key: {raw!r}")
                continue
            data[key] = (data[key] + " " + raw.strip()).strip()
            continue
        km = re.match(r"^([A-Za-z0-9_-]+):(?:\s+(.*))?$", raw)
        if not km:
            err(path, f"frontmatter line is not 'key: value': {raw!r}")
            key = None
            continue
        key, value = km.group(1), (km.group(2) or "").strip()
        if value[:1] in ("'", '"'):
            q = value[0]
            if not (len(value) > 1 and value.endswith(q)):
                err(path, f"frontmatter '{key}' opens a {q} quote it never closes")
            value = value[1:-1]
        elif value in (">", "|", ">-", "|-"):
            value = ""
        elif key != "metadata":
            if ": " in value:
                err(path, f"frontmatter '{key}' has ': ' in an unquoted value, which breaks YAML; reword or quote it")
            if " #" in value:
                err(path, f"frontmatter '{key}' has ' #' in an unquoted value, which YAML reads as a comment")
        data[key] = value
    return data


def check_skill(skill_dir: Path) -> None:
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        err(skill_dir, "skill folder has no SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text, skill_md)
    if fm is not None:
        extra = set(fm) - ALLOWED_KEYS
        if extra:
            err(skill_md, f"frontmatter keys not allowed: {', '.join(sorted(extra))} (allowed: {', '.join(sorted(ALLOWED_KEYS))})")
        fname = fm.get("name", "")
        if not fname:
            err(skill_md, "frontmatter is missing 'name'")
        else:
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fname) or len(fname) > 64:
                err(skill_md, f"name '{fname}' must be kebab-case and at most 64 characters")
            if fname != name:
                err(skill_md, f"name '{fname}' must match its folder name '{name}'")
        desc = fm.get("description", "")
        if not desc:
            err(skill_md, "frontmatter is missing 'description'")
        else:
            if len(desc) > 1024:
                err(skill_md, f"description is {len(desc)} characters; the limit is 1024")
            if "<" in desc or ">" in desc:
                err(skill_md, "description must not contain < or >")

    n_lines = text.count("\n") + 1
    if n_lines > MAX_SKILL_LINES:
        err(skill_md, f"SKILL.md is {n_lines} lines; keep it under {MAX_SKILL_LINES} and move detail into references/")

    # Every bundled file the skill points to must exist ("point only to files that exist").
    for ref in sorted(set(re.findall(r"(?<![\w/])((?:references|assets|scripts)/[A-Za-z0-9_.\-/]+)", text))):
        ref = ref.rstrip(".,)/")
        if not (skill_dir / ref).exists():
            err(skill_md, f"points to {ref}, which does not exist in the skill folder")

    # Test runs and eval files must not ship inside the installed folder.
    for p in skill_dir.rglob("*"):
        if p.name == ".DS_Store":
            continue
        if p.is_dir() and (p.name == "evals" or p.name.endswith("-workspace")):
            err(p, "eval/workspace folder inside a skill; move it to evals/<name>/ or workspaces/")
        elif p.is_file() and p.name in RUN_ARTIFACTS:
            err(p, "eval or test-run file inside a skill; move it to evals/<name>/ or workspaces/")

    if not (ROOT / "docs" / "skills" / f"{name}.md").is_file():
        err(skill_md, f"no docs/skills/{name}.md; add one with the skill's history, evidence and open items")


# ---------- README ----------

def repo_source() -> str:
    try:
        url = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"],
                             capture_output=True, text=True, check=True).stdout.strip()
        m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?$", url)
        if m:
            return m.group(1)
    except (OSError, subprocess.CalledProcessError):
        pass
    return FALLBACK_SOURCE


def check_readme(skill_names: list[str]) -> None:
    readme = ROOT / "README.md"
    if not readme.is_file():
        err(readme, "README.md is missing")
        return
    text = readme.read_text(encoding="utf-8")
    for m in PLACEHOLDERS.finditer(text):
        err(readme, f"placeholder '{m.group(0)}' left in README; use the real owner")
    source = repo_source()
    for m in re.finditer(r"npx skills add (\S+)", text):
        if m.group(1) != source:
            err(readme, f"install command uses '{m.group(1)}'; it should be '{source}'")
    for m in re.finditer(r"--skill\s+(\S+)", text):
        if m.group(1) not in skill_names:
            err(readme, f"install command names skill '{m.group(1)}', which is not in skills/")
    for name in skill_names:
        if f"(skills/{name}/SKILL.md)" not in text:
            err(readme, f"skills table has no row linking skills/{name}/SKILL.md")


# ---------- docs ----------

def sections(text: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"^## +(.+)$", text, re.M)]


def check_failures() -> None:
    folder = ROOT / "docs" / "failures"
    for f in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        if f.name == "README.md":
            continue
        text = f.read_text(encoding="utf-8")
        have = sections(text)
        missing = [s for s in FAILURE_SECTIONS if s not in have]
        if missing:
            err(f, f"failure note is missing section(s): {', '.join(missing)}")
            continue
        prevention = text.split("## Prevention", 1)[1].split("\n## ", 1)[0]
        if "scripts/" not in prevention and "manual review" not in prevention.lower():
            err(f, "Prevention must name a check in scripts/ or a 'Manual review' point")


def check_decisions() -> None:
    folder = ROOT / "docs" / "decisions"
    seen: dict[str, str] = {}
    for f in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        if f.name == "README.md":
            continue
        m = re.fullmatch(r"(\d{4})-[a-z0-9-]+\.md", f.name)
        if not m:
            err(f, "decision files are named NNNN-short-slug.md")
            continue
        if m.group(1) in seen:
            err(f, f"decision number {m.group(1)} is also used by {seen[m.group(1)]}")
        seen[m.group(1)] = f.name
        missing = [s for s in DECISION_SECTIONS if s not in sections(f.read_text(encoding="utf-8"))]
        if missing:
            err(f, f"decision record is missing section(s): {', '.join(missing)}")


def check_paths_in_docs() -> None:
    """Paths and links in agent-facing docs must point at files that exist."""
    files = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "README.md"]
    files += sorted((ROOT / "docs").rglob("*.md")) if (ROOT / "docs").is_dir() else []
    files += sorted((ROOT / ".github").rglob("*.yml")) if (ROOT / ".github").is_dir() else []
    for f in files:
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        for m in PATH_TOKEN.finditer(text):
            token = m.group(1).rstrip(".")
            nxt = text[m.end():m.end() + 1]
            if (nxt and nxt in "<*{") or "NNNN" in token:
                continue  # a pattern such as skills/<name>/, not a real path
            if not (ROOT / token).exists():
                err(f, f"mentions {token}, which does not exist")
        for m in re.finditer(r"\]\(([^)\s]+)\)", text):
            target = m.group(1).split("#", 1)[0]
            if not target or re.match(r"[a-z]+:", target):
                continue
            if not (f.parent / target).exists():
                err(f, f"link to {target} is broken")


# ---------- evals ----------

def check_evals(skill_names: list[str]) -> None:
    root = ROOT / "evals"
    for f in sorted(root.glob("*/evals.json")) if root.is_dir() else []:
        name = f.parent.name
        if name not in skill_names:
            err(f, f"evals for '{name}', but skills/{name} does not exist")
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err(f, f"invalid JSON: {e}")
            continue
        if data.get("skill_name") != name:
            err(f, f"skill_name should be '{name}'")
        ids = []
        for ev in data.get("evals", []):
            ids.append(ev.get("id"))
            if not ev.get("prompt"):
                err(f, f"eval {ev.get('id')} has no prompt")
            if not ev.get("expectations"):
                err(f, f"eval {ev.get('id')} has no expectations")
            for rel in ev.get("files", []):
                if not (ROOT / rel).exists():
                    err(f, f"eval {ev.get('id')} uses {rel}, which does not exist (paths are relative to the repo root)")
        if len(ids) != len(set(ids)):
            err(f, "eval ids must be unique")


def main() -> int:
    skill_names = sorted(p.name for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    if not skill_names:
        err(SKILLS, "no skills found")
    for name in skill_names:
        check_skill(SKILLS / name)
    check_readme(skill_names)
    gi = ROOT / ".gitignore"
    if not gi.is_file() or "workspaces/" not in gi.read_text(encoding="utf-8").split():
        err(gi, "must ignore workspaces/ so test runs are never committed")
    check_failures()
    check_decisions()
    check_paths_in_docs()
    check_evals(skill_names)

    if errors:
        print(f"check_repo: {len(errors)} problem(s)")
        for e in errors:
            print(f"  ERROR {e}")
        return 1
    print(f"check_repo: OK ({len(skill_names)} skill(s): {', '.join(skill_names)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
