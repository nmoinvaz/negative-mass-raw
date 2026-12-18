import json, math, os, sys, tempfile
import numpy as np
sys.path.insert(0, "/home/nathan/Source/negative-mass-i45/notes/ghost_admixture")
import admix_analyze as an
import admix_report as rp

def synth_file(path, B, dx, gam, Delta, s_fade, tb0, bad_tpp=False, seed=0, jmax=16, noise=5e-4):
    """One planted (B, dx) file in the admix_bisect.py format: subcritical rho ~ delta^(-2 gamma), supercritical
    R_h ~ delta^gamma and W_psi / w ~ delta^s, a 4 % log-periodic wiggle at P = Delta / gamma, extrema t_k = T - c exp(-k Delta / 2)."""
    rng = np.random.default_rng(seed)
    P = an.REF[2]["Delta"] / an.REF[2]["gamma"]
    ps = math.sqrt(0.18503 ** 2 + B ** 2)
    with open(path, "w") as f:
        f.write(json.dumps(dict(kind="cfg", B=B, cfg=dict(n=2, dx=dx, Lg=125.0 * dx), code="planted")) + "\n")
        for j in range(jmax + 1):
            d = 10 ** (-1.6 - 0.4 * j)
            wig = 1.0 + 0.04 * math.cos(2 * math.pi * math.log(d) / P + 0.7)
            for sgn in (-1, 1):
                tk = [5.0 - 0.9 * math.exp(-k * Delta / 2.0) + 3e-7 * rng.standard_normal() for k in range(8)]
                rec = dict(kind="eval", stage="ladder", p=ps * (1 + sgn * d), B=B, status=0 if sgn < 0 else 1,
                           ext=[[t, 0.0, 0.0] for t in tk], hz=[])
                if sgn < 0:
                    rec["rho_max"] = 0.5 * d ** (-2 * gam) * wig * math.exp(noise * rng.standard_normal())
                else:
                    rec["rho_max"] = 1e9
                    for thr, fac in ((0.5, 0.6), (0.9, 0.9), (0.99, 1.0), (0.999, 1.05)):
                        rpsi = 0.3 * fac * d ** s_fade * wig * math.exp(noise * rng.standard_normal())
                        tpp = -0.01 if (bad_tpp and j == 5 and thr == 0.99) else 0.01
                        rec["hz"].append(dict(thr=thr, Rh=0.9 * fac * d ** gam * wig * math.exp(noise * rng.standard_normal()),
                                              ratio=tb0 ** 2 + rpsi, ratio_psi=rpsi, tb=tb0, tpp=tpp))
                f.write(json.dumps(rec) + "\n")
        f.write(json.dumps(dict(kind="result", pstar=ps, lo=ps, hi=ps, tol=1e-10, evals_new=0, wall_new=0.0,
                                wall_session=0.0, misclassified=0, B=B)) + "\n")

def build(mut, td, seed0=0):
    gam, Delta = an.REF[2]["gamma"], an.REF[2]["Delta"]
    s_true = 2 * abs(an.REF[2]["mu"]) * gam
    paths = []
    for iB, B in enumerate((0.0, 0.04, 0.08)):
        for idx, dx in enumerate((1e-4, 5e-5)):
            if mut == "one_dx" and dx != 5e-5:
                continue
            g, D, s = gam, Delta, s_true
            if B > 0 and mut == "plant_gamma": g *= 1.08
            if B > 0 and mut == "plant_Delta": D *= 1.10
            if B > 0 and mut == "plant_fade": s *= 1.4
            if B == 0 and mut == "plant_control": g *= 1.08
            path = os.path.join(td, f"B{B:g}_dx{dx:g}.jsonl")
            synth_file(path, B, dx, g, D, s, 0.3 + B, bad_tpp=(mut == "plant_tpp" and B == 0.08), seed=seed0 + 10 * iB + idx)
            paths.append(path)
    return paths

if __name__ == "__main__":
    mut = sys.argv[1] if len(sys.argv) > 1 else "none"
    td = tempfile.mkdtemp(prefix="admix_report_plant_")
    paths = build(mut, td)
    runs = rp.load_runs(paths, 2)
    res, s_ref = rp.evaluate(runs, 2)
    print(rp.table(runs))
    for k, v in res.items():
        print(k, v["verdict"])
        for row in v["rows"]:
            print("   ", {True: "ok", False: "FAIL", None: "?"}[row["met"]], row["item"], row["text"][:200])
