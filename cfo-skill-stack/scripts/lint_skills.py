#!/usr/bin/env python3
"""Lint CFO-stack skills against STANDARDS.md.

Usage: python3 scripts/lint_skills.py [skill-name ...]   (no args = all skills)
Exit code 1 if any skill fails. Prints one line per problem.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CATALOG = (ROOT / "CATALOG.md").read_text()
CATALOG_NAMES = set(re.findall(r"^\| `([a-z0-9-]+)`", CATALOG, re.M))

REQUIRED_SECTIONS = [
    "## When to use",
    "## Inputs",
    "## Procedure",
    "## Decision rules",
    "## Deliverable",
    "## Red flags",
    "## Common mistakes",
    "## Cadence",
    "## Sources",
]
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")


def lint(name: str) -> list[str]:
    errs = []
    d = SKILLS / name
    f = d / "SKILL.md"
    if not f.exists():
        return [f"{name}: SKILL.md missing"]
    text = f.read_text()
    lines = text.count("\n") + 1
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errs.append(f"{name}: no YAML frontmatter")
    else:
        fm = m.group(1)
        nm = re.search(r"^name:\s*(\S+)", fm, re.M)
        if not nm or nm.group(1) != name:
            errs.append(f"{name}: frontmatter name != folder name")
        if not NAME_RE.match(name) or "anthropic" in name or "claude" in name:
            errs.append(f"{name}: invalid name")
        desc = re.search(r"^description:\s*>?-?\s*\n?(.*?)(?=^\w+:|\Z)", fm, re.M | re.S)
        dtext = " ".join(desc.group(1).split()) if desc else ""
        if not (150 <= len(dtext) <= 1024):
            errs.append(f"{name}: description length {len(dtext)} outside 150-1024")
        if "metadata:" not in fm:
            errs.append(f"{name}: metadata block missing")
    if lines > 500:
        errs.append(f"{name}: SKILL.md {lines} lines > 500")
    if lines < 120:
        errs.append(f"{name}: SKILL.md only {lines} lines (thin)")
    for s in REQUIRED_SECTIONS:
        if s not in text:
            errs.append(f"{name}: missing section '{s}'")
    if "Model routing" not in text:
        errs.append(f"{name}: no 'Model routing' line")
    if not re.search(r"\d", text.split("## Formulas")[-1] if "## Formulas" in text else text):
        errs.append(f"{name}: no numbers found")
    if name not in CATALOG_NAMES:
        errs.append(f"{name}: not in CATALOG.md")
    for ref in re.findall(r"`(?:skills/[a-z0-9-]+/)?references/([^`]+\.md)`", text):
        if not (d / "references" / ref).exists():
            errs.append(f"{name}: references/{ref} cited but missing")
    rdir = d / "references"
    if rdir.exists():
        for r in rdir.glob("*.md"):
            rt = r.read_text()
            if rt.count("\n") > 100 and not re.search(r"(?i)contents", rt[:1500]):
                errs.append(f"{name}: {r.name} >100 lines without table of contents")
    ev = d / "evals" / "evals.json"
    if not ev.exists():
        errs.append(f"{name}: evals/evals.json missing")
    else:
        try:
            data = json.loads(ev.read_text())
            if len(data) < 3:
                errs.append(f"{name}: fewer than 3 evals")
        except json.JSONDecodeError as e:
            errs.append(f"{name}: evals.json invalid JSON ({e})")
    return errs


def main() -> int:
    names = sys.argv[1:] or sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    all_errs = []
    for n in names:
        all_errs += lint(n)
    for e in all_errs:
        print(e)
    print(f"checked {len(names)} skill(s), {len(all_errs)} problem(s)")
    return 1 if all_errs else 0


if __name__ == "__main__":
    sys.exit(main())
