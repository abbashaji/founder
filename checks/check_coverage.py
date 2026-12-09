#!/usr/bin/env python3
"""Check docs/concepts/coverage.md against the two concept catalogues."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOGUES = ["docs/concepts/founder-playbook.md", "docs/concepts/sdlc-playbook.md"]
COVERAGE = "docs/concepts/coverage.md"
ARCH = "docs/architecture.md"
ID_RE = re.compile(r"^[A-Z]{2}-[A-Z]+-\d+$")
MODULE_RE = re.compile(r"^MODULE:\s*(\S+)\s+-")
MAX_LINES = 30


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
        return fh.read().splitlines()


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def short(label, items, limit=8):
    items = list(items)
    shown = ", ".join(items[:limit])
    more = " (+%d more)" % (len(items) - limit) if len(items) > limit else ""
    return "%s [%d]: %s%s" % (label, len(items), shown, more)


def main():
    try:
        catalogue = []
        for path in CATALOGUES:
            for line in read(path):
                if line.startswith("|"):
                    first = cells(line)[0]
                    if ID_RE.match(first):
                        catalogue.append(first)
        modules = []
        for line in read(ARCH):
            m = MODULE_RE.match(line)
            if m:
                modules.append(m.group(1))
        coverage_lines = read(COVERAGE)
    except OSError as exc:
        print("cannot read input: %s" % exc)
        return 1

    rows = []
    for line in coverage_lines:
        if not line.startswith("|"):
            continue
        c = cells(line)
        if c[0] == "ID" or set(c[0]) <= set("-: "):
            continue
        if len(c) < 3:
            c = c + [""] * (3 - len(c))
        rows.append((c[0], c[1], "|".join(c[2:]).strip()))

    cat_set = set(catalogue)
    seen = {}
    for rid, _, _ in rows:
        seen[rid] = seen.get(rid, 0) + 1
    missing = [i for i in catalogue if i not in seen]
    extra = [i for i in seen if i not in cat_set]
    dupes = [i for i, n in seen.items() if n > 1]
    valid = set(modules) | {"gap"}
    bad_mod = ["%s=%s" % (r, m) for r, m, _ in rows if m not in valid]
    bad_note = [r for r, _, n in rows if len(n) < 5]

    problems = []
    if missing:
        problems.append(short("(a) missing from matrix", missing))
    if extra:
        problems.append(short("(b) not in a catalogue", extra))
    if dupes:
        problems.append(short("(c) duplicates", dupes))
    if bad_mod:
        problems.append(short("(d) unknown module", bad_mod))
    if bad_note:
        problems.append(short("(e) note under 5 chars", bad_note))
    if not modules:
        problems.append("no MODULE lines found in %s" % ARCH)
    if problems:
        for p in problems[:MAX_LINES]:
            print(p)
        return 1

    counts = {}
    for _, m, _ in rows:
        counts[m] = counts.get(m, 0) + 1
    print("OK: %d concepts covered" % len(rows))
    for m in modules:
        print("%s: %d" % (m, counts.get(m, 0)))
    print("gaps: %d" % counts.get("gap", 0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
