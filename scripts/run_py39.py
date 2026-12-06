#!/usr/bin/env python3
"""Run a Python 3.10+ script on Python 3.9 by turning on postponed annotations.

    python3 scripts/run_py39.py <script.py> [args...]

skill-creator's eval viewer (eval-viewer/generate_review.py) uses type hints
like `str | None`, which raise TypeError on the Mac's system Python 3.9 when the
function is defined. Compiling the script with `from __future__ import
annotations` semantics makes those hints lazy, so it runs unchanged. It does not
help with other 3.10+ features (match statements, etc.).
"""
import __future__
import os
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
path = os.path.abspath(sys.argv[1])
sys.argv = [path] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(path))
with open(path, encoding="utf-8") as fh:
    src = fh.read()
code = compile(src, path, "exec", flags=__future__.annotations.compiler_flag, dont_inherit=True)
exec(code, {"__name__": "__main__", "__file__": path})
