"""Contract check for interactive HTML topics (see .claude/skills/hackccm-html-topic/contract.md).

    python -m acumen_core.html_topic_check path/to/Topic.html [...]

Exit code 1 when any file has errors. `check(html)` returns (errors, warnings).
The ingest watcher runs this before accepting an .html drop.
"""
from __future__ import annotations

import re
import sys

MAX_BYTES = 400_000
WARN_BYTES = 200_000

_EXTERNAL = [
    (r"<link\b", "external <link> (fonts/CSS must be inline)"),
    (r"<script\b[^>]*\bsrc\s*=", "external <script src> (inline scripts only)"),
    (r"<img\b[^>]*\bsrc\s*=\s*[\"']?(https?:)?//", "remote <img> (inline SVG/CSS only)"),
    (r"url\(\s*[\"']?(https?:)?//", "remote url(...) in CSS"),
    (r"@import\b", "@import in CSS"),
    (r"<(iframe|object|embed|form|base)\b", "forbidden element"),
    (r"\bfetch\s*\(|XMLHttpRequest|navigator\.sendBeacon|new\s+WebSocket", "network call in script"),
]


def check(html: str):
    errors, warnings = [], []
    size = len(html.encode("utf-8", "replace"))
    if size > MAX_BYTES:
        errors.append(f"file is {size // 1024} KB; limit is {MAX_BYTES // 1000} KB")
    elif size > WARN_BYTES:
        warnings.append(f"file is {size // 1024} KB; aim for under {WARN_BYTES // 1000} KB")
    for pat, msg in _EXTERNAL:
        if re.search(pat, html, re.I):
            errors.append(msg)
    if not re.search(r"<title>\s*\S", html, re.I):
        errors.append("missing <title> (use the clean topic title)")
    if not re.search(r"<h2\b", html, re.I):
        errors.append("no <h2> sections (they drive the portal's table of contents)")
    if not re.search(r"\[data-theme\s*=\s*[\"']?dark", html):
        errors.append('no dark scheme: add a [data-theme="dark"] block that redefines the colour variables')
    if not re.search(r"prefers-color-scheme", html):
        warnings.append("no prefers-color-scheme fallback for standalone viewing")
    if not re.search(r"<meta[^>]+name=[\"']viewport", html, re.I):
        warnings.append("missing viewport meta")
    if re.search(r"position\s*:\s*fixed", html, re.I):
        warnings.append("position:fixed breaks inside the auto-height portal frame")
    if re.search(r"\b\d+\s*vh\b", html):
        warnings.append("vh units can loop with the auto-height frame; use px/rem")
    if not re.search(r"<section\b[^>]*\bid=", html, re.I):
        warnings.append("no <section id=...> blocks")
    if re.search(r"#(?:fff|ffffff)\b", re.sub(r"var\(--[^)]*\)", "", html), re.I) and not re.search(r"\[data-theme\s*=\s*[\"']?dark[^{]*\{[^}]*--", html):
        warnings.append("hard-coded white without variables; dark scheme may look wrong")
    return errors, warnings


def main(argv=None):
    paths = (argv if argv is not None else sys.argv[1:])
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        with open(p, "r", encoding="utf-8", errors="replace") as f:
            errs, warns = check(f.read())
        print(f"{p}: {'FAIL' if errs else 'ok'}")
        for e in errs:
            print(f"  [X] {e}")
        for w in warns:
            print(f"  [!] {w}")
        bad += bool(errs)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
