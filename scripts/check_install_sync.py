#!/usr/bin/env python3
"""Show whether the skills installed on this machine match the repo.

    python3 scripts/check_install_sync.py            # report only, always exits 0
    python3 scripts/check_install_sync.py --strict   # exit 1 if any installed copy differs

`npx skills add mitchelony/mitchel-skills` installs from GitHub's default
branch into ~/.agents/skills/<name>, and ~/.claude/skills/<name> is usually a
symlink to it. So a change on a branch, or one merged after the last install,
is not in the installed copy. Run this before telling anyone their installed
skill "already has" a change. Local only; CI does not run it.

Standard library only, Python 3.9 compatible.
"""
from __future__ import annotations

import filecmp
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
INSTALL_DIRS = [HOME / ".agents" / "skills", HOME / ".claude" / "skills"]
LOCK = HOME / ".agents" / ".skill-lock.json"
IGNORE = {".DS_Store"}


def differing_files(a: Path, b: Path, prefix: str = "") -> list[str]:
    cmp = filecmp.dircmp(a, b, ignore=list(IGNORE))
    out = [f"{prefix}{n} (only in repo)" for n in cmp.left_only]
    out += [f"{prefix}{n} (only installed)" for n in cmp.right_only]
    _, mismatch, errs = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    out += [f"{prefix}{n} (differs)" for n in mismatch + errs]
    for sub in cmp.common_dirs:
        out += differing_files(a / sub, b / sub, f"{prefix}{sub}/")
    return out


def git(*args: str) -> str:
    try:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True,
                              text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def main() -> int:
    strict = "--strict" in sys.argv[1:]
    lock = {}
    if LOCK.is_file():
        try:
            lock = json.loads(LOCK.read_text(encoding="utf-8")).get("skills", {})
        except json.JSONDecodeError:
            print(f"warning: could not read {LOCK}")
    head = git("rev-parse", "--short", "HEAD")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    print(f"repo: {branch} @ {head}")

    drift = False
    for skill in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        seen = set()
        installs = []
        for base in INSTALL_DIRS:
            p = base / skill.name
            if p.exists() and os.path.realpath(p) not in seen:
                seen.add(os.path.realpath(p))
                installs.append(p)
        entry = lock.get(skill.name, {})
        src = f" (npx skills: {entry.get('source')} @ {entry.get('commit', '')[:7]}, {entry.get('updatedAt', '?')})" if entry else ""
        if not installs:
            print(f"- {skill.name}: not installed")
            continue
        for p in installs:
            real = Path(os.path.realpath(p))
            diffs = differing_files(skill, real)
            where = str(p).replace(str(HOME), "~") + (f" -> {str(real).replace(str(HOME), '~')}" if real != p else "")
            if diffs:
                drift = True
                print(f"- {skill.name}: DIFFERS from repo at {where}{src}")
                for d in diffs:
                    print(f"    {d}")
            else:
                print(f"- {skill.name}: matches repo at {where}{src}")
    if drift:
        print("\nInstalled copies lag the repo. After the change is merged to main, refresh with:\n"
              "  npx skills add mitchelony/mitchel-skills --skill <name> -g")
    return 1 if (strict and drift) else 0


if __name__ == "__main__":
    sys.exit(main())
