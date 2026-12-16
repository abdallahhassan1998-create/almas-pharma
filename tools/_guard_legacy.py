# -*- coding: utf-8 -*-
"""Add an accidental-run guard to the legacy site generators (additive, reversible)."""
import ast
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["build_site.py", "redesign_2026.py", "flightpath_style.py", "premium.py",
         "final_branding.py", "add_forms.py", "enrich_content.py"]
GUARD = (
    "# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py\n"
    "import sys as _sys\n"
    "if __name__ == '__main__' and '--force-legacy' not in _sys.argv:\n"
    "    raise SystemExit('LEGACY generator: use \"python tools/build_v2.py\". '\n"
    "                     'Re-run with --force-legacy only if you intend to overwrite site/.')\n"
    "# --- end guard\n"
)

for name in FILES:
    p = os.path.join(ROOT, "tools", name)
    raw = open(p, "rb").read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    if "LEGACY GUARD" in text:
        print("already guarded:", name)
        continue
    new = GUARD + text
    try:
        ast.parse(new)
    except SyntaxError as e:
        print("SKIP (would break syntax):", name, e)
        continue
    open(p, "wb").write((b"\xef\xbb\xbf" if bom else b"") + new.encode("utf-8"))
    print("guarded:", name)
