"""Synthetic winding2 logs for the planted check of `boxcheck` on the continuity boxes (B1): dev/fake_cb_<X>/{logs,done}, for the box names of a track file.
The numbers are written here, not read from a run.  Usage: python3 mk_fake_cb.py TRACK.json   (TRACK = the planted track dev/dev_P11.json)
  A  every CB box counts +1, planted difference +1, rc 0                                              expect all pass
  B  as A, but the 2nd box counts 0, the 3rd has planted difference 0, the 4th exits rc 1, the 5th has no log     expect 4 failures
  C  every CB box counts 0 (an empty continuity box), difference +1, rc 0                             expect all fail"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.append(os.path.expanduser("~/Source/negative-mass-i517/phase2/nonradial"))
import compact_polar_restart517 as M
names = [n for n, _ in M.box_jobs(json.load(open(sys.argv[1])), False, "on_")]
for X in "ABC":
    d = f"{ROOT}/dev/fake_cb_{X}"; os.makedirs(f"{d}/logs", exist_ok=True); os.makedirs(f"{d}/done", exist_ok=True)
    for i, n in enumerate(names):
        w, df, rc = (0 if X == "C" else 1), 1, 0
        if X == "B":
            if i == 1: w = 0
            if i == 2: df = 0
            if i == 3: rc = 1
            if i == 4: continue
        open(f"{d}/logs/{n}.log", "w").write(f"RESULT x: winding = {w:+.4f}  (max phase step 0.30 rad, min|D| 1.00e-03)\n"
                                             f"PLANTED x: expected 1 planted zeros inside; count with the factor {w + df:+.4f}, without {w:+.4f}, difference {df:+.4f}  PASS\n")
        open(f"{d}/done/{n}.rc", "w").write(f"{rc}\n")
print(len(names), "boxes:", names[:6])
