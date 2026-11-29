#!/usr/bin/env python3
"""Cut the excerpt of #349's printed output that the script of #428 types as targets: families pm1, pm1m and even, the
series h, S11, Op, Om, lines verbatim. usage: gen_targets.py <e349 output> > excerpt.txt"""
import re
import sys

KEEP_FAM = ("pm1", "pm1m", "even")
KEEP_SER = ("h", "S11", "Op", "Om")


def excerpt(lines):
    out, fam, ser = [], None, None
    for ln in lines:
        m = re.match(r"^  family (\w+) \(jets through a_(\d+)\):$", ln)
        if m:
            fam, ser = m.group(1), None
            if fam in KEEP_FAM:
                out.append(ln)
            continue
        if fam not in KEEP_FAM:
            continue
        m = re.match(r"^      (\w+): known below eta\^(-?\d+)", ln)
        if m:
            ser = m.group(1)
            if ser in KEEP_SER:
                out.append(ln)
            continue
        if re.match(r"^      \S", ln) or re.match(r"^    \S", ln):
            ser = None
            continue
        if ser in KEEP_SER and re.match(r"^        eta\^(-?\d+): ", ln):
            out.append(ln)
    return out


if __name__ == "__main__":
    text = open(sys.argv[1]).read().splitlines()
    print("\n".join(excerpt(text)))
