#!/usr/bin/env python3
"""reduce_full.py: `walkdump --full ""` on stdin -> for each case one line `name|outcome|steps`, then one line per
step: the bits of x, and 1 if an estimate was recorded at that step. predict.py reads this."""
import sys

buf = []
cases = 0
for line in sys.stdin:
    if line.startswith("  "):
        f = line.split()  # i, x=decimal, x bits, state (6 words), n_rel, then the estimate (5 words) or "-"
        buf.append(f"{f[2]} {0 if f[-1] == '-' else 1}")
    elif " steps=" in line:
        name, rest = line.split(" steps=", 1)
        assert len(buf) == int(rest.split()[0]), line
        print(f"{name}|{rest.split('outcome=')[1].split()[0]}|{len(buf)}")
        print("\n".join(buf))
        buf = []
        cases += 1
assert cases > 0 and not buf, (cases, len(buf))
