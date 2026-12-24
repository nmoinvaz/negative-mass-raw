#!/usr/bin/env python3
"""collect_muts7.py DIR [--dict]: the newly fired checks of each mutation log in DIR (the last numbered log of a name), its exit code, and (with --dict) the MUTATIONS literal."""
import glob, os, re, sys
d = sys.argv[1]
out = {}
for f in sorted(glob.glob(os.path.join(d, "*.log"))):
    nm = re.sub(r"\.\d+$", "", os.path.basename(f)[:-4])
    txt = open(f).read()
    mt = re.search(r"newly fired (\[.*?\])(?:\n|$)", txt)
    rc = re.search(r"rc=(\d+)\s*$", txt)
    out[nm] = (eval(mt.group(1)) if mt else None, int(rc.group(1)) if rc else None, os.path.basename(f))
for nm, (new, rc, f) in sorted(out.items()):
    print(f"{nm:16s} rc={rc} newly fired {new}  ({f})")
if "--dict" in sys.argv:
    print("MUTATIONS = {")
    for nm, (new, rc, f) in sorted(out.items()):
        print(f"    {nm!r}: {new!r},")
    print("}")
