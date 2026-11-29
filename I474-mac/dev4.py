"""dev 4 (not a record): is the start artifact obs - pred = 2.77e-38 mu the lower-limit term Phi~(0) - Phi(0) of the shifted nodes?"""
import os, sys, time
import mpmath as mp
REPO = os.path.expanduser("~/Source/negative-mass-i474/notes/wormhole_largeD")
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omega7_g9 as D
import omega7_g9_followups_437 as s1
import omega7_g9_followups_437_s2 as s2
import omega7_g9_mast as mast
import omega7_g9_num as nm
import omega7_g9_red as red
import copy

CG = s2.CG
JS = ("N2", "N3", "NL", "MX")


def shifted(nd, e, jv):
    s = copy.copy(nd)
    g = dict(nd.gen)
    th, C = g["th"], g["C"]
    eK2, eK3 = e["K2"], e["K3"]
    g["K2"] = [x + eK2 for x in g["K2"]]
    g["K3"] = [x + eK3 for x in g["K3"]]
    g["D4"] = [x + e["D4"] for x in g["D4"]]
    g["MX"] = [x + e["MX"] for x in g["MX"]]
    g["N2"] = [x + eK2 * t + e["N2"] for x, t in zip(g["N2"], th)]
    g["N3"] = [x + eK3 * t + e["N3"] for x, t in zip(g["N3"], th)]
    g["NL"] = [x + eK2 * c / 2 + e["NL"] for x, c in zip(g["NL"], C)]
    s.gen = g
    s.pw = {}
    s.pvals = None
    s.Jn2, s.Jn3, s.Jnl, s.Jmx = (jv[k] for k in JS)
    return s


def shifts(ev, evt, th, Cv):
    e = {g: evt[g] - ev[g] for g in ("K2", "K3", "D4", "MX")}
    e["N2"] = evt["N2"] - ev["N2"] - e["K2"] * th
    e["N3"] = evt["N3"] - ev["N3"] - e["K3"] * th
    e["NL"] = evt["NL"] - ev["NL"] - e["K2"] * Cv / 2
    return e


D.MUTATE = None
red.D = D
mast.D = D
red.CACHE = os.path.expanduser("~/Source/negative-mass-raw/I379-mac/chain_weights_cache.pkl")
bc = red.BC()
mp.mp.dps = 140
Phi = s1.sigma_F(list(bc.R.steps))
fp2, _ = s1.fp_phi(Phi, bc.kit, "pi2")
ce = s2.consts_pi2()
V = int(sys.argv[1]) if len(sys.argv) > 1 else 18
B = nm.PanelK(40, mp.mpf(1) / 2, V)
nd = nm.Nodes8(B)
ev = s1.end_values(B, nd)
cs = mp.exp(-(mp.mpf(B.P) * B.w) ** 2 / 2)
gi = s2.g_ind(mp.asin(cs), ce)
mu = mp.mpf(1)
evt = dict(ev)
for g in CG:
    evt[g] = ev[g] + mu * (gi[g] - ev[g])
e = shifts(ev, evt, ev["th"], ev["C"])
print("offsets:", {k: mp.nstr(v, 5) for k, v in e.items()}, flush=True)
nds = shifted(nd, e, {k: evt[k] for k in JS})
s1.setw7(nd, mp.mpf(0))
s1.setw7(nds, mp.mpf(0))
v0 = nd.valuesX(Phi)
v1 = nds.valuesX(Phi)
d = [b - a for a, b in zip(v0, v1)]
th = nd.gen["th"]
print("M nodes", len(d))
for j in (0, 1, 2, 3, 5, 10, 20, 39, 40, 80, len(d) // 2, len(d) - 2, len(d) - 1):
    print(f"node {j:4d} theta {mp.nstr(th[j], 6):>14}  Phi~ - Phi {mp.nstr(d[j], 8)}")
print("artifact obs-pred (dev2, mu 1): 2.77e-38")
