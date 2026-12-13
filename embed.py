#!/usr/bin/env python3
"""Copy questions.json into the quiz page as its built-in question set.

Run this after editing questions.json if you open the page by double-clicking it,
or before sending the page to someone else. Usage: python3 embed.py
"""
import json
import re
import sys
from pathlib import Path

here = Path(__file__).parent
MARK = '<script type="application/json" id="builtin">'
pages = [p for p in sorted(here.glob("*.html")) if MARK in p.read_text(encoding="utf-8")]
if len(pages) != 1:
    sys.exit(f"Expected one quiz page in this folder, found {len(pages)}: {', '.join(p.name for p in pages) or 'none'}")
page = pages[0]

try:
    data = json.loads((here / "questions.json").read_text(encoding="utf-8"))
except json.JSONDecodeError as e:
    sys.exit(f"questions.json is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}")

# "<" is escaped so that question text can never close the script element.
text = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
html, n = re.subn(
    r'(<script type="application/json" id="builtin">).*?(</script>)',
    lambda m: f"{m[1]}\n{text}\n{m[2]}",
    page.read_text(encoding="utf-8"),
    count=1,
    flags=re.S,
)
if n != 1:
    sys.exit(f'Could not find the built-in question block in "{page.name}".')
page.write_text(html, encoding="utf-8")
print(f"Embedded {len(data['scenarios'])} scenarios and {len(data['quickCalls'])} quick calls in {page.name}.")
