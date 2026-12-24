#!/usr/bin/env python3
"""compare_tokens.py REF.log NEW.log [NEW2.log ...]: the CHECK lines of NEW logs against REF, token by token (whitespace split).
Written for #288 (criterion C2, DESIGN.md). Reports, per check, the number of tokens and the differing pairs; times (a token that is a
number followed by `s`, or `NNNs`) are listed apart as "time-like" when both tokens look like times. Exit 0 always (the reading is the
report's); prints a summary line with the counts."""
import re
import sys

TIME = re.compile(r"^[\d.]+s?$")


def checks(path):
    out = {}
    for line in open(path, errors="replace"):
        if line.startswith("CHECK "):
            name = line[6:].split(":", 1)[0]
            out[name] = line.split()
    return out


ref = checks(sys.argv[1])
new = {}
for p in sys.argv[2:]:
    new.update(checks(p))
tot = nd = 0
for name in ref:
    if name not in new:
        print(f"{name}: not in the new logs")
        continue
    a, b = ref[name], new[name]
    diffs = [(x, y) for x, y in zip(a, b) if x != y]
    if len(a) != len(b):
        diffs.append(("<length>", f"{len(a)} vs {len(b)}"))
    tot += min(len(a), len(b))
    nd += len(diffs)
    print(f"{name}: {min(len(a), len(b))} tokens, {len(diffs)} differ" + ("" if not diffs else ": " + "; ".join(f"{x!r} -> {y!r}" for x, y in diffs[:12])))
print(f"TOTAL: {tot} tokens in {len(ref)} reference checks, {nd} differ; checks only in the new logs: {sorted(set(new) - set(ref))}")
