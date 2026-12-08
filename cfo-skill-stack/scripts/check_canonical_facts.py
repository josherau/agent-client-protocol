#!/usr/bin/env python3
"""Cross-skill consistency check for law/rate-dependent facts.

Every skill is self-contained, so the same 2026 figure appears in many files
(e.g. 21 references/rates-*.md copies). This script holds the ONE canonical value
for each fact and flags any skill file that states the fact with a different number.

Annual refresh (each January):
  1. Add the new year's block to CANONICAL_BY_YEAR below (values, sources). Keep the old
     year: its check stays live until that year's skills are retired.
  2. Run:  python3 scripts/check_canonical_facts.py
  3. Fix every flagged file, then re-run evals for the touched skills.

Year handling: the 2026 patterns match a statement of a fact with or without a year label,
but skip any statement whose matched span names 2027. The 2027 patterns only match a
statement that names 2027 between the label and the number, so a 2026 figure written under
a 2027 label is flagged. Each year also checks that resources/rates/rates-<year>.md and every
skill copy of references/rates-<year>.md that carries the canonical heading contain that
year's canonical values (PRESENCE below).

Usage: python3 scripts/check_canonical_facts.py      (exit 1 on conflicts)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
TAX_YEARS = (2026, 2027)
TAX_YEAR = 2026  # kept for importers of the old single-year constant
REPO = Path(__file__).resolve().parent.parent
RATES_DIR = REPO / "resources" / "rates"

# label: (regex that identifies a statement of the fact, canonical value string, allowed other values, source)
CANONICAL_2026 = {
    "SALT cap 2026": (r"SALT cap[^\n|]{0,40}?(?:2026)?[^\n|]{0,20}?USD ?([0-9][0-9,]{3,})", "40,400",
                      {"40,000", "10,000"},  # 2025 value and 2030 / phase-down floor, allowed when labeled
                      "OBBBA §70120; Thomson Reuters 2026 inflation summary"),
    "Sec 179 limit 2026": (r"§ ?179[^\n|]{0,40}?USD ?([0-9][0-9,.]+M?) ?(?:limit|expens)", "2,560,000",
                           {"2.56M", "2,500,000", "2.5M"}, "Rev. Proc. 2025-32"),
    "SS wage base 2026": (r"(?:Social Security|OASDI) wage base[^\n|]{0,40}?USD ?([0-9][0-9,]{5,})", "184,500",
                          {"176,100"}, "SSA COLA fact sheet, Oct 2025; Federal Register 2025-19763"),
    "1099-NEC threshold": (r"1099-NEC[^\n|]{0,60}?USD ?([0-9][0-9,]{2,})", "2,000",
                           {"600"}, "OBBBA §70433; applies to payments after 2025-12-31"),
    "199A threshold single 2026": (r"199A[^\n|]{0,80}?USD ?([0-9][0-9,]{5,}) ?(?:\(?single|for single)", "201,750",
                                   {"197,300"}, "Rev. Proc. 2025-32"),
    "QSBS cap": (r"(?:QSBS|1202)[^\n|]{0,80}?cap[^\n|]{0,30}?USD ?([0-9][0-9,.]*M)", "15M",
                 {"10M"}, "OBBBA §70431; stock issued after 2025-07-04 (USD 10M for earlier stock)"),
    "Kroll ERP": (r"Kroll(?:'s)?(?: recommended)?(?: US)? (?:ERP|equity risk premium)[^\n|]{0,20}?([0-9.]+%)", "5.0%",
                  {"5%"}, "Kroll, reaffirmed 2026-09-02"),
}


CANONICAL = CANONICAL_2026  # backwards-compatible name

# 2027 facts. A pattern only fires when the statement names 2027 between label and number.
# Kroll ERP: canonical None = no 2027 figure is published as of 2026-12-08, so any 2027-labeled number is flagged.
CANONICAL_2027 = {
    "SALT cap 2027": (r"SALT cap[^\n|]{0,40}?2027[^\n|]{0,20}?USD ?([0-9][0-9,]{3,})", "40,804",
                      {"10,000"},  # 2030 floor / phase-down floor, allowed when labeled
                      "IRC §164(b)(7)(A)(iii): 101% of the 2026 amount of 40,400"),
    "Sec 179 limit 2027": (r"§ ?179[^\n|]{0,40}?2027[^\n|]{0,20}?USD ?([0-9][0-9,.]+M?) ?(?:limit|expens)", "2,640,000",
                           {"2.64M"}, "Rev. Proc. 2026-35 §3.26"),
    "SS wage base 2027": (r"(?:Social Security|OASDI) wage base[^\n|]{0,40}?2027[^\n|]{0,20}?USD ?([0-9][0-9,]{5,})", "192,300",
                          set(), "SSA COLA notice, 91 FR 67380 (Fed. Reg. doc. 2026-21796, 2026-10-26)"),
    "1099-NEC threshold 2027": (r"1099-NEC[^\n|]{0,60}?2027[^\n|]{0,20}?USD ?([0-9][0-9,]{2,})", "2,100",
                                set(), "IRC §6041(a); Rev. Proc. 2026-35 §3.52"),
    "199A threshold single 2027": (r"199A[^\n|]{0,80}?2027[^\n|]{0,20}?USD ?([0-9][0-9,]{5,}) ?(?:\(?single|for single)", "208,300",
                                   set(), "Rev. Proc. 2026-35 §3.28(1)"),
    "QSBS cap 2027": (r"(?:QSBS|1202)[^\n|]{0,80}?cap[^\n|]{0,30}?2027[^\n|]{0,20}?USD ?([0-9][0-9,.]*M)", "15.48M",
                      {"10M"}, "IRC §1202(b)(4)(B); Rev. Proc. 2026-35 §3.42(1) (USD 15,480,000); USD 10M is the cap for stock issued on or before 7/4/2025"),
    "Kroll ERP 2027": (r"Kroll(?:'s)?(?: recommended)?(?: US)? (?:ERP|equity risk premium)[^\n|]{0,20}?2027[^\n|]{0,20}?([0-9.]+%)", None,
                       set(), "no Kroll recommendation for 2027 published as of 2026-12-08"),
}

CANONICAL_BY_YEAR = {2026: CANONICAL_2026, 2027: CANONICAL_2027}

# Strings that every canonical rates file for that year must contain (one per money fact).
PRESENCE = {
    2026: {"SALT cap": "40,400", "Sec 179 limit": "2,560,000", "SS wage base": "184,500",
           "1099-NEC threshold": "2,000", "199A threshold single": "201,750"},
    2027: {"SALT cap": "40,804", "Sec 179 limit": "2,640,000", "SS wage base": "192,300",
           "1099-NEC threshold": "2,100", "199A threshold single": "208,300", "QSBS cap": "15,480,000"},
}


def check_year(year: int, conflicts: list) -> None:
    for f in sorted(ROOT.rglob("*.md")):
        text = f.read_text()
        for label, (rx, canon, allowed, src) in CANONICAL_BY_YEAR[year].items():
            for m in re.finditer(rx, text, re.I):
                if year == 2026 and "2027" in m.group(0):
                    continue  # a 2027-labeled statement belongs to the 2027 check
                val = m.group(1).rstrip(".,")
                if val != canon and val not in allowed:
                    line = text.count("\n", 0, m.start()) + 1
                    want = canon if canon is not None else "none published"
                    conflicts.append(f"{f.relative_to(ROOT)}:{line}: {label} stated as {val}, canonical {want} ({src})")
    # canonical values must appear in the year's canonical rates files (resources copy + family copies in skills)
    files = [RATES_DIR / f"rates-{year}.md"] + sorted(ROOT.glob(f"*/references/rates-{year}.md"))
    for f in files:
        rel = f.relative_to(REPO) if f.exists() else f
        if not f.is_file():
            if year == 2027:
                conflicts.append(f"{rel}: canonical rates file for {year} is missing")
            continue
        text = f.read_text()
        if not text.startswith(f"# Tax rates and thresholds, tax year {year}"):
            continue  # skill-specific rates file, not the canonical family
        for label, needle in PRESENCE[year].items():
            if needle not in text:
                conflicts.append(f"{rel}: {year} canonical {label} value {needle} not found")


def main() -> int:
    conflicts = []
    for y in TAX_YEARS:
        before = len(conflicts)
        check_year(y, conflicts)
        print(f"tax_year {y}: {len(conflicts) - before} conflict(s) across {len(CANONICAL_BY_YEAR[y])} canonical facts")
    for c in conflicts:
        print(c)
    return 1 if conflicts else 0


if __name__ == "__main__":
    sys.exit(main())
