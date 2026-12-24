import glob, os
R=os.path.expanduser("~/out236/raw/I236-negative-mass-sprite1/runs")
print("| log | command | exit |"); print("|---|---|---|")
for fn in sorted(glob.glob(R+"/*.log")):
    t=open(fn).read().splitlines()
    if not t: continue
    cmd=t[0].split("bounce_complex.py ",1)[1] if "bounce_complex.py" in t[0] else t[0]
    ex=[l for l in t if l.startswith("exit ")]
    print(f"| {os.path.basename(fn)} | `{cmd.replace('/home/sprite/out236/raw/I236-negative-mass-sprite1/','')}` | {ex[-1][5:] if ex else 'no exit line (killed or running)'} |")
