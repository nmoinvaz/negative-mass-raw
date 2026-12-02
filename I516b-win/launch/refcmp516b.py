"""refcmp516b.py: copies each I516b-win run's r_min beside the stored r_min of the same code, h and C in an earlier raw folder.

Usage: python -I -X utf8 refcmp516b.py <raw root>   (prints markdown to stdout, no threshold, no verdict).
Reference: code 1 and code 2 at h = 0.00015625 (hC) and code 1 at h = 0.000078125 (hD) from I514-win; code 2 at h = 0.000078125 (hD)
from I516-win. r_min: code 1 = `ESC rmin` of the last log line; code 2 = levels[-1].boundary.rmin_esc of the json. h and C are read from
each json and must match, else the row says so.
"""
import json
import os
import re
import sys

root = sys.argv[1]


def jl(p):
    return json.load(open(p, encoding="utf-8"))


def rmin1(folder, name, tag, C):
    log = os.path.join(root, folder, "logs", "c1_%s_C%s.log" % (tag, C))
    last = [l for l in open(log, encoding="utf-8").read().splitlines() if l.strip()][-1]
    return float(re.search(r"ESC rmin (\S+?);", last).group(1))


rows = []
for code, tag, C, new, refdir in [
        ("1", "hD", "0.2", "I516b-win", "I514-win"), ("1", "hD", "0.3", "I516b-win", "I514-win"),
        ("1", "hC", "0.2", "I516b-win", "I514-win"), ("1", "hC", "0.3", "I516b-win", "I514-win"),
        ("2", "hD", "0.2", "I516b-win", "I516-win"), ("2", "hD", "0.3", "I516b-win", "I516-win"),
        ("2", "hC", "0.2", "I516b-win", "I514-win"), ("2", "hC", "0.3", "I516b-win", "I514-win")]:
    if code == "1":
        fn = "%s_C%s_e-1_rc0.02.json" % (tag, C)
        jn, jr = jl(os.path.join(root, new, "runs", fn)), jl(os.path.join(root, refdir, "runs", fn))
        a, b = rmin1(new, None, tag, C), rmin1(refdir, None, tag, C)
        hn, hr = jn["h"], jr["h"]
    else:
        fn = "sc_%s_C%s_e-1.json" % (tag, C)
        jn, jr = jl(os.path.join(root, new, "runs2", fn)), jl(os.path.join(root, refdir, "runs2", fn))
        a, b = jn["levels"][-1]["boundary"]["rmin_esc"], jr["levels"][-1]["boundary"]["rmin_esc"]
        hn, hr = jn["h"], jr["h"]
    ok = "h, C match" if (hn == hr and jn["C"] == jr["C"]) else "h or C DIFFER (%r %r, %r %r)" % (hn, hr, jn["C"], jr["C"])
    rows.append("| %s | %s | %s | %.15g | %s | %.15g | %.3g | %s |" % (code, tag, C, a, refdir, b, abs(a - b), ok))

print("| code | h | C | I516b-win r_min | reference | reference r_min | difference | check |")
print("|---|---|---|---|---|---|---|---|")
print("\n".join(rows))
