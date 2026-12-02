"""Synthetic winding2 logs and a synthetic track for the sweep checker (`sweep`), written into dev/fake_sw_<X>/{logs,done} and dev/fake_sw_track.json.  No D is evaluated.
  A  tracked root 1.6e-4 + 0.0885i in tile t21; PC 1, t21 1, every other tile 0, ALL 1           -> all pass
  B  as A but ALL 0                                                                               -> SW2 fires
  C  as A but PC 0                                                                                -> SW3 fires
  D  as A but t21 0 and ALL 0 (the tile counts and ALL agree, the root's tile misses it)          -> SW4 fires
  E  as A but the misplant run of t12 exits 0 (the planted check does not fire)                   -> SW1 t12 fires
Usage: python3 mk_fake_sweep.py   (from anywhere; imports the module for the box names only)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.append(os.path.expanduser("~/Source/negative-mass-i517/phase2/nonradial"))   # PYTHONPATH goes first
import compact_polar_restart517 as M
s1 = complex(1.6e-4, 0.0885)
json.dump({"zero": "s1", "stars": [{"ok": True, "alpha": 1.0095759485, "spec": "a1.0096", "s": [s1.real, s1.imag], "prev": [1.7e-4, 0.09]}]}, open(f"{ROOT}/dev/fake_sw_track.json", "w"))
def mk(d, name, rc, cnt, diff):
    open(f"{d}/logs/{name}.log", "w").write(f"RESULT {name}: winding = {cnt:+.4f}  (max phase step 0.30 rad)\nPLANTED {name}: difference {diff:+.4f}  {'PASS' if rc == 0 else 'FAIL'}\n")
    open(f"{d}/done/{name}.rc", "w").write(f"{rc}\n")
for X in "ABCDE":
    d = f"{ROOT}/dev/fake_sw_{X}"; os.makedirs(f"{d}/logs", exist_ok=True); os.makedirs(f"{d}/done", exist_ok=True)
    for name, rr, ii, pl in M.sweep_boxes(s1):
        c = {"PC": 1, "t21": 1, "ALL": 1}.get(name, 0)
        if X == "B" and name == "ALL": c = 0
        if X == "C" and name == "PC": c = 0
        if X == "D" and name in ("t21", "ALL"): c = 0
        mk(d, f"sw_{name}", 0, c, 1); mk(d, f"sw_{name}_m_misplant", 1, c, 0); mk(d, f"sw_{name}_m_reverse", 1, -c, -1)
        if X == "E" and name == "t12": mk(d, f"sw_{name}_m_misplant", 0, c, 0)
print("written")
