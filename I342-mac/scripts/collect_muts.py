#!/usr/bin/env python3
"""collect_muts.py OUTDIR [--declared MODULE_DICT]: reads the mutation logs of OUTDIR (the last numbered log of each name), prints the newly fired sets as a Python dict literal and the names whose log has no
summary line (an error). With --check, compares each log's declared set with the newly fired one (MATCH lines)."""
import ast, glob, os, re, sys
out = sys.argv[1]
logs = {}
for f in glob.glob(os.path.join(out, "*.log")):
    base = os.path.basename(f)[:-4]
    mt = re.match(r"^(.*?)(?:\.(\d+))?$", base)
    name, num = mt.group(1), int(mt.group(2) or 1)
    if name not in logs or num > logs[name][0]:
        logs[name] = (num, f)
res, bad = {}, []
for name, (num, f) in sorted(logs.items()):
    line = [ln for ln in open(f) if ln.startswith("mutation ")]
    if not line:
        bad.append((name, f))
        continue
    mt = re.search(r"newly fired (\[.*?\]), declared (\[.*?\]): (MATCH|DIFFERENT)", line[-1])
    res[name] = (ast.literal_eval(mt.group(1)), ast.literal_eval(mt.group(2)), mt.group(3))
print("MUTATIONS = {")
for n, (new, dec, st) in sorted(res.items()):
    print(f"    {n!r}: {new!r},")
print("}")
print(f"# {len(res)} with a summary line; without: {[n for n, _ in bad]}")
if "--check" in sys.argv:
    print("# MATCH:", sum(1 for v in res.values() if v[2] == "MATCH"), "DIFFERENT:", [n for n, v in res.items() if v[2] != "MATCH"])
