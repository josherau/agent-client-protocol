#!/usr/bin/env python3
"""Sync the canonical tax-rates file for a year into every skill that holds a copy.

Canonical files live in resources/rates/rates-<year>.md. A skill "holds a copy of
the canonical family" for year Y when its references/rates-Y.md starts with the
canonical heading "# Tax rates and thresholds, tax year Y". Skill-specific rates
files (other headings) are never touched. A new year is pushed to every skill that
held the family copy of the prior year (so 2027 goes to the same skills as 2026).

Usage:
  python3 scripts/sync_rates.py [--year YYYY ...]            copy canonical into every target
  python3 scripts/sync_rates.py --check [--year YYYY ...]    report drift, change nothing

No --year means every year that has a canonical file. Exit 1 if --check finds a
missing or differing copy, or if the canonical file is missing.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
CANON_DIR = ROOT / "resources" / "rates"


def heading(year: int) -> str:
    return f"# Tax rates and thresholds, tax year {year}"


def holds_family(skill: Path, year: int) -> bool:
    f = skill / "references" / f"rates-{year}.md"
    if not f.is_file():
        return False
    first = f.read_text(errors="replace").split("\n", 1)[0]
    return first.startswith(heading(year))


def targets(year: int) -> list[Path]:
    """Skills holding the family copy for `year`, or for any earlier year (copies propagate forward)."""
    out = []
    for s in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        if any(holds_family(s, y) for y in range(2020, year + 1)):
            out.append(s)
    return out


def years_available() -> list[int]:
    return sorted(int(m.group(1)) for p in CANON_DIR.glob("rates-*.md") if (m := re.fullmatch(r"rates-(\d{4})\.md", p.name)))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report differences, change nothing")
    ap.add_argument("--year", type=int, action="append", help="tax year (repeatable)")
    args = ap.parse_args()
    years = args.year or years_available()
    if not years:
        print(f"no canonical rates files in {CANON_DIR.relative_to(ROOT)}")
        return 1
    bad = 0
    for y in years:
        canon = CANON_DIR / f"rates-{y}.md"
        if not canon.is_file():
            print(f"{y}: canonical file {canon.relative_to(ROOT)} missing")
            bad += 1
            continue
        data = canon.read_bytes()
        tgts = targets(y)
        same = differ = missing = written = 0
        for s in tgts:
            dest = s / "references" / f"rates-{y}.md"
            if dest.is_file() and dest.read_bytes() == data:
                same += 1
                continue
            state = "differs" if dest.is_file() else "missing"
            if args.check:
                print(f"{y}: {dest.relative_to(ROOT)} {state}")
                differ += state == "differs"
                missing += state == "missing"
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                written += 1
                print(f"{y}: wrote {dest.relative_to(ROOT)} ({state})")
        if args.check:
            bad += differ + missing
            print(f"{y}: {len(tgts)} target skill(s), {same} identical, {differ} differ, {missing} missing")
        else:
            print(f"{y}: {len(tgts)} target skill(s), {same} already identical, {written} written")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
