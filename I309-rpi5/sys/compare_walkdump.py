#!/usr/bin/env python3
"""compare_walkdump.py BASE_LOG RUN_LOG [--expect=FILE]

The case lines of two walkdump logs (one hash per walk over every step bit for bit), by case name. Prints the walks that
differ with both step counts, last x and outcome. Exit 0 when none differs, 1 otherwise."""
import re, sys

LINE = re.compile(r"^(.+?) steps=(\d+) hash=([0-9a-f]{16}) last_x=(\S+) outcome=(\S+)(.*?) loc=(.*)$")


def read(path):
    out = {}
    for l in open(path):
        m = LINE.match(l.rstrip("\n"))
        if m:
            assert m[1] not in out, f"case twice in {path}: {m[1]}"
            out[m[1]] = m.groups()[1:]
    assert out, f"no case line in {path}"
    return out


base, run = read(sys.argv[1]), read(sys.argv[2])
assert set(base) == set(run), f"case sets differ: {sorted(set(base) ^ set(run))[:10]}"
diff = [k for k in base if base[k][:5] != run[k][:5]]
kept = sum(base[k][3] == run[k][3] for k in diff)
loc = sum(base[k][5] != run[k][5] for k in base)
print(f"cases {len(base)}, walks that differ {len(diff)} (outcome kind unchanged in {kept}), loc counts that differ {loc}")
for k in diff:
    a, b = base[k], run[k]
    print(f"  {k}: steps {a[0]} -> {b[0]}, last_x {a[2]} -> {b[2]}, outcome {a[3]} -> {b[3]}")
sys.exit(1 if diff else 0)
