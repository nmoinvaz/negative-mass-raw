import glob, os
R = os.path.expanduser("~/out361/raw/I361-negative-mass-sprite1")
rows = []
for f in sorted(glob.glob(R + "/*.cmd")):
    n = os.path.basename(f)[:-4]
    cmd = open(f).read().strip().replace(os.path.expanduser("~"), "~")
    cmd = cmd.replace("nice -n 10 ~/venv/bin/python ", "").replace("~/out361/raw/I361-negative-mass-sprite1/", "RAW/")
    rc = open(R + "/" + n + ".rc").read().strip() if os.path.exists(R + "/" + n + ".rc") else "?"
    rows.append((n, cmd, rc))
print("| run | command (from notes/wormhole_next, `python mu_first_order.py` unless shown) | exit |")
print("|---|---|---|")
for n, c, rc in rows:
    c = c.replace("mu_first_order.py ", "")
    print(f"| {n} | `{c}` | {rc} |")
