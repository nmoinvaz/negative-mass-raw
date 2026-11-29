#!/usr/bin/env python3
"""dev (#428): fill README.template.md from check_table.md, mut_table.md (fill_sets.py) and the logs; writes ../README.md."""
import os, re, subprocess
D = os.path.expanduser("~/Source/negative-mass-raw/I428-rpi5/dev")
R = os.path.expanduser("~/Source/negative-mass-i428")
t = open(f"{D}/README.template.md").read()
sha = lambda p: subprocess.check_output(["sha256sum", f"{R}/notes/warp/{p}"], text=True).split()[0]
commit = subprocess.check_output(["git", "-C", R, "rev-parse", "--short", "HEAD"], text=True).strip()
mut = open(f"{D}/mut_table.md").read().rstrip("\n")
checks = [re.match(r"\[PASS\] (\w+):", l).group(1) for l in open(f"{D}/ctl/base.log") if l.startswith("[PASS]")]
byc = {c: [] for c in checks}
for row in mut.splitlines():
    n, _, fl = [x.strip() for x in row.strip("|").split("|")]
    for c in fl.split(", "):
        byc[c].append(n.strip("`"))
percheck = "\n".join(f"| `{c}` | {', '.join('`' + n + '`' for n in byc[c])} |" for c in checks)
remarks = open(f"{D}/remarks.md").read().replace("@@PERCHECK@@", percheck)
for k, v in {"@@SCRIPT_COMMIT@@": commit, "@@SCRIPT_SHA@@": sha("conical_closure_eta0_ind2.py"),
             "@@E376_SHA@@": sha("conical_closure_eta0_ind.py"), "@@E347_SHA@@": sha("conical_closure_ind.py"), "@@NMUT@@": "30",
             "@@CHECK_TABLE@@": open(f"{D}/check_table.md").read().rstrip("\n"), "@@MUT_TABLE@@": mut, "@@REMARKS@@": remarks}.items():
    assert k in t, k
    t = t.replace(k, v)
assert "@@" not in t
open(f"{D}/../README.md", "w").write(t)
print("README.md written,", t.count("\n"), "lines")
