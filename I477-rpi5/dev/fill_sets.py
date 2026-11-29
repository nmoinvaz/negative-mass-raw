#!/usr/bin/env python3
"""dev (#477): copy the measured failing sets of dev/ctl/<name>.log into the MUTATIONS table of the script and write the README
mutation table (dev/mut_table.md). Reads only the FAILED: lines; the logs are never changed. usage: fill_sets.py [--write]"""
import ast, os, re, sys, textwrap
RAW = os.path.expanduser("~/Source/negative-mass-raw/I477-rpi5/dev")
SCRIPT = os.path.expanduser("~/Source/negative-mass-i477/notes/warp/conical_closure_eta0_ind3.py")
src = open(SCRIPT).read()
i = src.index("MUTATIONS = {")
j = src.index("\n}\n", i) + 3
block = src[i:j]
entries = re.findall(r'^    "([\w-]+)": \((None|\((?:[^()]|\n)*?\)), "(.*)"\),$', block, re.M)
names = [n for n, _, _ in entries]
print(len(names), "mutations")
checks = [l.split("]")[1].split(":")[0].strip() for l in open(f"{RAW}/ctl/base.log") if l.startswith("[PASS]")]
assert len(checks) == 14, checks
out, md, union = [], [], set()
for n, _, what in entries:
    failed = [a for a in [l[8:].strip() for l in open(f"{RAW}/ctl/{n}.log") if l.startswith("FAILED: ")][0].split(",") if a]
    assert failed, n
    assert set(failed) <= set(checks), (n, set(failed) - set(checks))
    failed = [c for c in checks if c in failed]
    union |= set(failed)
    body = ", ".join(f'"{c}"' for c in failed)
    lines = textwrap.wrap(body, 112)
    if len(lines) == 1:
        tup = f"({body},)" if len(failed) == 1 else f"({body})"
        out.append(f'    "{n}": ({tup}, "{what}"),')
    else:
        out.append(f'    "{n}": (\n        (' + ("\n         ".join(lines)) + f'),\n        "{what}"),')
    md.append(f"| `{n}` | {what} | {', '.join(failed)} |")
new = "MUTATIONS = {\n" + "\n".join(out) + "\n}\n"
open(f"{RAW}/mut_table.md", "w").write("\n".join(md) + "\n")
alone = {c: [n for n, _, _ in entries if [a for a in [l[8:].strip() for l in open(f"{RAW}/ctl/{n}.log") if l.startswith("FAILED: ")][0].split(",") if a] == [c]] for c in checks}
print("checks without a control:", [c for c in checks if c not in union])
print("checks that are the sole target of a control:", {c: v for c, v in alone.items() if v})
print("checks never alone:", [c for c, v in alone.items() if not v])
if "--write" in sys.argv:
    open(SCRIPT, "w").write(src[:i] + new + src[j:])
    print("written")
