"""Writes logs/plan_post.md of #520 from runs/time520.json and runs/raytime520.json (every number is read from them)."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
old = json.load(open(f"{R}/runs/time520.json")); ray = json.load(open(f"{R}/runs/raytime520.json"))
eta0, eta1 = sys.argv[1], sys.argv[2]
import re
tl = [int(m.group(1)) for l in open(f"{R}/../I517-rpi5/logs/track_s1.log") if "ACCEPTED" in l for m in [re.search(r"\((\d+) s\)", l)]]
t0, t1 = min(tl), max(tl)
byal = {round(r["alpha"], 6): r for r in old}
o = lambda a: byal[a]["sec_D"]
guess = byal[1.0125]
rr = [r["sec_D_ray"] for r in ray]
dil = ray[-1]
n = guess["planes"][1]["nchunks"]
pl = [
    f"Step 1 (rpi5, logs and json in `I520-rpi5`, every number generated from them by `scripts/plan_post.py`). One old D costs "
    f"{o(1.02):.1f} s at 1.0200, {o(1.0175):.1f} s at 1.0175, {o(1.015):.1f} s at 1.0150 and {guess['sec_D']:.1f} s at the 1.0125 guess. "
    f"Cause: the scalar plane starts at R_s - r_m = 40 / Re k- = {guess['rs_minus_rm_predicted']:.0f} (Re k- = {guess['kminus'][0]:.3e}, "
    f"the guess has Im s = {guess['s'][1]:.4f} > 1 - w = {guess['one_minus_w']:.4f}) and takes {n} chunks, {guess['planes'][1]['sec']:.0f} s.",
    f"Step 2 method (ray continuation, declared in README part 2 before any real reading): the decaying planes are defined by decay along "
    f"r = r_m + t e^(-i theta), theta = 0.6, length 40 / rate from the eigenvalues there, not 40 / Re k-. One D costs "
    f"{min(rr):.1f} to {max(rr):.1f} s over the six guesses from 1.0300 to the dilute star ({dil['sec_D_ray']:.1f} s there, {ray[3]['sec_D_ray']:.1f} s at 1.0125).",
    "First the planted check (a zero planted near the branch point, through the new D), with its mutations; then the track at 0.0025 steps with F3-F8, the "
    "box counts on the physical sheet, and the NP-scan repeat with a cubic predictor and 0.0025 steps.",
    f"ETA, not assuming equal cost per star (#517's {len(tl)} accepted stars took {t0} to {t1} s each and the new track has 11 variants for F7 instead of 8): "
    f"{eta0} to {eta1} local (rpi5) for the track, boxes and repeat; the closing post follows.",
]
open(f"{R}/logs/plan_post.md", "w").write("\n".join(pl) + "\n")
print("\n".join(pl))
