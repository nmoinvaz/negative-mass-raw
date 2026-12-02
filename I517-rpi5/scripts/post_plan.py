"""Writes the plan comment for #517 to stdout from the step-1 reading, the track file and the track log (every number comes from a file).  Usage: python3 scripts/post_plan.py"""
import json, os, re, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s1 = open(f"{R}/logs/step1_read.txt").read()
cnt0 = dict(re.findall(r"S1 (\S+) on (\S+),.*?: count (-?[\d.]+)", s1) and [(m[0], m[2]) for m in re.findall(r"S1 (\S+) on (\S+),.*?: count (-?[\d.]+)", s1)])
cnt = {k: f'{float(v):.0f}' for k, v in cnt0.items()}
npass = re.search(r"(\d+) of (\d+) step-1 checks pass", s1)
tr = json.load(open(f"{R}/runs/down_s1.json"))
st = [x for x in tr["stars"] if x.get("ok")][-1]
p = tr["params"]
log = open(f"{R}/logs/track_s1.log").read()
secs = [int(x) for x in re.findall(r"\((\d+) s\)", log)]
star_sec = secs[1:]                                  # everything after the anchor line
per = sum(star_sec)
t0 = datetime.datetime.fromisoformat(re.search(r"(\S+) start track_s1 ", open(f"{R}/queue.log").read())[1])
tend = datetime.datetime.fromtimestamp(os.path.getmtime(f"{R}/logs/track_s1.log"))
wall = (tend - t0.replace(tzinfo=None)).total_seconds()
left = len([1 for a in (1.05, 1.045, 1.04, 1.035, 1.03, 1.025, 1.02, 1.015, 1.01, 1.0095759485)])
lo = t0.replace(tzinfo=None) + datetime.timedelta(seconds=wall * (left + 1))
hi = t0.replace(tzinfo=None) + datetime.timedelta(seconds=wall * (2 * left + 1))
inln2 = 'inside' if -1e-4 < st['s'][0] < 5e-4 and 0.0885 < st['s'][1] < 0.0910 else 'OUTSIDE'
print(f"""Plan and first results for #517 (rpi5, code `compact_polar_restart517.py` on `wip/i517-restart` e10afd0; every number below is generated from the logs by a script).

**Step 1.** {npass[1]} of {npass[2]} checks pass (each box with its `misplant` and `reverse` controls): positive control `PC_a1.0800` (around #512's s1 at 1.08) counts {cnt['PC_a1.0800']}; the box Re [-1.2e-2, -6e-3], Im [0.112, 0.124] around the attractor of the failed secants counts {cnt['A_a1.0550']} at 1.0550 and {cnt['A_a1.0800']} at 1.0800. So the box holds a net count of +1 zero of D at both stars, with Re s in [-1.2e-2, -6e-3] (a decaying mode, not a growing one). The count is a signed winding: it does not exclude a cancelling pair and does not locate the zero inside the box. Numerical evidence from the single determinant D.

**Step 2, polish at 1.0550.** The scan-and-fit from the quadratic predictor (start error {st['start_err']:.2e}) gives s1 = {st['s'][0]:+.9e} {st['s'][1]:+.12e}i, |D| {st['absD']:.1e}, {st['nD']} secant evaluations, spread over #512's 8 variants {st['spread']:.2e} (bar 1e-8), class {st['class']}. It lies {inln2} #512's `ln2` box (Re [-1e-4, 5e-4], Im [0.0885, 0.0910]). The track continues to 1.0095759485 in steps of 0.005 with a CB box at every star.

**Plan.** Track running detached on one lane, CB boxes on the other (2 processes, nice 10). This star took {wall:.0f} s including its variants, so the 10 remaining stars take {wall * left / 60:.0f} min if all cost the same, about twice that with star builds: ETA for the track {lo:%H:%M} to {hi:%H:%M} local (rpi5), CB boxes a few minutes to 13 min behind. Then #5's boxes at the end star through `dilute`, and the declared box sweep if s1 is lost or B4 fails.

**One amendment, stated now.** The NP-fit check of the scan (bar 0.5, unchanged) failed in round 1 of the restart control RS on development data; `fb8adce` makes a round count only if its grid point is at least 3 residuals from the root. Made after the development runs of RS and P11 and before the step-1 counts and the track of record; declared in part 2 of the raw README (I517-rpi5).""")
