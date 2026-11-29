"""dev 2 (not a record): planted end values mu (fraction of the end error g_ind - g_grid applied by start offsets), J = planted end values ("end") or pi/2 values ("star")."""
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
DPS = int(os.environ.get("DPS", "140"))
JS = ("N2", "N3", "NL", "MX")


class NodesSh(nm.Nodes8):
    def __init__(self, B, e, jvals):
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
        self.Jn2, self.Jn3, self.Jnl, self.Jmx = (jvals[k] for k in JS)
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
    return min(digs), diffs[0], q1


def shifts(ev, evt, th, Cv):
    e = {g: evt[g] - ev[g] for g in ("K2", "K3", "D4", "MX")}
    e["N2"] = evt["N2"] - ev["N2"] - e["K2"] * th
    e["N3"] = evt["N3"] - ev["N3"] - e["K3"] * th
    e["NL"] = evt["NL"] - ev["NL"] - e["K2"] * Cv / 2
    return e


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
    t1 = time.time()
    ce = s2.consts_pi2()
    print(f"consts_pi2 ({time.time()-t1:.0f} s)", flush=True)
    for V in Vs:
        mp.mp.dps = DPS
        t1 = time.time()
        B = nm.PanelK(40, mp.mpf(1) / 2, V)
        nd = nm.Nodes8(B)
        r, d0, q1 = rd6(nd, bc)
        ev = s1.end_values(B, nd)
        e2g = s2.e2(nd, ev, fp2, Phi)
        print(f"V {V}: base RD6 {r:.2f} diff {mp.nstr(d0, 6)} E2_grid {mp.nstr(e2g, 6)} q1 {mp.nstr(q1, 6)} uV {mp.nstr(mp.sqrt(mp.expm1(mp.mpf(B.P*B.w)**2)), 4)} ({time.time()-t1:.0f} s)", flush=True)
        t1 = time.time()
        cs = mp.exp(-(mp.mpf(B.P) * B.w) ** 2 / 2)
        gi = s2.g_ind(mp.asin(cs), ce)
        evi = dict(ev); evi.update(gi)
        e2i = s2.e2(nd, evi, fp2, Phi)
        e2is = s2.e2(nd, evi, fp2, Phi, jv=ce)
        print(f"   E2_ind(J=end) {mp.nstr(e2i, 6)}  E2_ind(J*) {mp.nstr(e2is, 6)} ({time.time()-t1:.0f} s)", flush=True)
        th, Cv = ev["th"], ev["C"]
        for mu in (mp.mpf(1) / 2, 1, 2):
            evt = dict(ev)
            for g in CG:
                evt[g] = ev[g] + mu * (gi[g] - ev[g])
            e = shifts(ev, evt, th, Cv)
            for jm in ("end", "star"):
                t1 = time.time()
                jv = {k: evt[k] for k in JS} if jm == "end" else {k: ce[k] for k in JS}
                ndS = NodesSh(B, e, jv)
                rs, ds, _ = rd6(ndS, bc)
                pred = s2.e2(nd, evt, fp2, Phi, jv=(evt if jm == "end" else ce))
                print(f"   mu {mp.nstr(mu,3)} J {jm}: RD6 {rs:.2f} diff {mp.nstr(ds, 6)} pred {mp.nstr(pred, 6)} obs-pred {mp.nstr(ds-pred, 3)} ({time.time()-t1:.0f} s)", flush=True)


main()
