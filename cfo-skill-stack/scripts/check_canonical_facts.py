#!/usr/bin/env python3
"""Cross-skill consistency check for law/rate-dependent facts.

Every skill is self-contained, so the same 2026 figure appears in many files
(e.g. 21 references/rates-*.md copies). This script holds the ONE canonical value
for each fact and flags any skill file that states the fact with a different number.

Annual refresh (each January):
  1. Update CANONICAL below (tax_year, values, sources).
  2. Run:  python3 scripts/check_canonical_facts.py
  3. Fix every flagged file, then re-run evals for the touched skills.

Usage: python3 scripts/check_canonical_facts.py      (exit 1 on conflicts)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
TAX_YEAR = 2026

# label: (regex that identifies a statement of the fact, canonical value string, allowed other values, source)
CANONICAL = {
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


def main() -> int:
    conflicts = []
    for f in sorted(ROOT.rglob("*.md")):
        text = f.read_text()
        for label, (rx, canon, allowed, src) in CANONICAL.items():
            for m in re.finditer(rx, text, re.I):
                val = m.group(1).rstrip(".,")
                if val != canon and val not in allowed:
                    line = text.count("\n", 0, m.start()) + 1
                    conflicts.append(f"{f.relative_to(ROOT)}:{line}: {label} stated as {val}, canonical {canon} ({src})")
    for c in conflicts:
        print(c)
    print(f"tax_year {TAX_YEAR}: {len(conflicts)} conflict(s) across {len(CANONICAL)} canonical facts")
    return 1 if conflicts else 0


if __name__ == "__main__":
    sys.exit(main())
