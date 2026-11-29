"""dev 1 (not a record): shifted start errors on the grid's own generators, V given on argv."""
import os, sys, time
import mpmath as mp
REPO = os.path.expanduser("~/Source/negative-mass-i474/notes/wormhole_largeD")
sys.path.insert(0, REPO)
import omega7_g9 as D
import omega7_g9_followups_437 as s1
import omega7_g9_followups_437_s2 as s2
import omega7_g9_mast as mast
import omega7_g9_num as nm
import omega7_g9_red as red

CG = s2.CG
DPS = 140


class NodesSh(nm.Nodes8):
    """Nodes8 whose cumulative generators start at e (start-error offsets, derivative relations kept): K2, K3, D4, MX + e; N2 + e_K2 th, N3 + e_K3 th, NL + e_K2 C/2"""
    def __init__(self, B, e, jmode="grid", jstar=None):
        super().__init__(B)
        g = self.gen
        th, C = g["th"], g["C"]
        eK2, eK3 = e["K2"], e["K3"]
        g["K2"] = [x + eK2 for x in g["K2"]]
        g["K3"] = [x + eK3 for x in g["K3"]]
        g["D4"] = [x + e["D4"] for x in g["D4"]]
        g["MX"] = [x + e["MX"] for x in g["MX"]]
        g["N2"] = [x + eK2 * t + e["N2"] for x, t in zip(g["N2"], th)]
        g["N3"] = [x + eK3 * t + e["N3"] for x, t in zip(g["N3"], th)]
        g["NL"] = [x + eK2 * c / 2 + e["NL"] for x, c in zip(g["NL"], C)]
        self.pw = {}
        if jmode == "grid":
            integrands = (g["K2"], g["K3"], [a * b for a, b in zip(g["lt"], g["K2"])], [2 * a * a - b**4 for a, b in zip(C, g["lt"])])
            self.Jn2, self.Jn3, self.Jnl, self.Jmx = (mp.fdot(self.Wf, f) for f in integrands)
        else:
            self.Jn2, self.Jn3, self.Jnl, self.Jmx = jstar
        self.pvals = None


def rd6(nd, bc):
    digs, diffs = [], []
    for o7 in (mp.mpf(0), mp.mpf(1) / 2):
        s1.setw7(nd, o7)
        q1 = nd.integral(nd.valuesX(bc.I))
        q2 = nd.integral(nd.valuesX(bc.If)) + nd.pr_value(bc.Bsum)
        digs.append(float(nm.digits(q1, q2)))
        diffs.append(q1 - q2)
    s1.setw7(nd, mp.mpf(0))
    return min(digs), diffs[0]


def main():
    Vs = [int(a) for a in sys.argv[1:]]
    D.MUTATE = None
    red.D = D
    mast.D = D
    red.CACHE = os.path.expanduser("~/Source/negative-mass-raw/I379-mac/chain_weights_cache.pkl")
    bc = red.BC()
    mp.mp.dps = DPS
    Phi = s1.sigma_F(list(bc.R.steps))
    fp2, _ = s1.fp_phi(Phi, bc.kit, "pi2")
    for V in Vs:
        mp.mp.dps = DPS
        t1 = time.time()
        B = nm.PanelK(40, mp.mpf(1) / 2, V)
        nd = nm.Nodes8(B)
        r, d0 = rd6(nd, bc)
        ev = s1.end_values(B, nd)
        e2g = s2.e2(nd, ev, fp2, Phi)
        print(f"V {V}: base RD6 {r:.2f} diff {mp.nstr(d0, 6)} E2_grid {mp.nstr(e2g, 6)} ({time.time()-t1:.0f} s)", flush=True)
        ce = s2.consts_pi2()
        cs = mp.exp(-(mp.mpf(B.P) * B.w) ** 2 / 2)
        gi = s2.g_ind(mp.asin(cs), ce)
        evi = dict(ev); evi.update(gi)
        e2i = s2.e2(nd, evi, fp2, Phi)
        print(f"   E2_ind {mp.nstr(e2i, 6)}; end errors g_grid - g_ind: " + ", ".join(f"{g} {mp.nstr(ev[g]-gi[g], 3)}" for g in CG), flush=True)
        th, Cv = ev["th"], ev["C"]
        for lam in (1, mp.mpf(1)/2):                     # lam = fraction of the end error removed
            e = {g: lam * (gi[g] - ev[g]) for g in ("K2", "K3", "D4", "MX")}
            e["N2"] = lam * (gi["N2"] - ev["N2"]) - e["K2"] * th
            e["N3"] = lam * (gi["N3"] - ev["N3"]) - e["K3"] * th
            e["NL"] = lam * (gi["NL"] - ev["NL"]) - e["K2"] * Cv / 2
            for jm in ("grid", "star"):
                t1 = time.time()
                js = (ce["N2"], ce["N3"], ce["NL"], ce["MX"]) if jm == "star" else None
                ndS = NodesSh(B, e, jm, js)
                rs, ds = rd6(ndS, bc)
                print(f"   lam {mp.nstr(lam,3)} J {jm}: RD6 {rs:.2f} diff {mp.nstr(ds, 6)} ({time.time()-t1:.0f} s)", flush=True)


main()
