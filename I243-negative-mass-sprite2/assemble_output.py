#!/usr/bin/env python3
"""assembles notes/black_universe/polar_mads_output.txt from the raw folder (logs/, results/); usage: assemble_output.py RAWDIR > polar_mads_output.txt"""
import glob, json, math, cmath, os, subprocess, sys
R = sys.argv[1]
def cat(fn, header=None):
    if header: print("\n# " + header)
    if os.path.exists(fn):
        for l in open(fn).read().splitlines(): print(l)
    else: print("(missing: %s)" % os.path.basename(fn))
print("# polar_mads.py outputs of record, assembled from negative-mass-raw I243-negative-mass-sprite2 (logs/ and results/) by assemble_output.py")
print("# machine: Fly sprite negative-mass-sprite2, nice 10, OMP_NUM_THREADS=1, at most 4 processes")
cat(R + "/logs/derive.txt", "polar_mads.py derive (logs/derive.txt)")
cat(R + "/logs/check.txt", "polar_mads.py check (logs/check.txt)")
print("\n# polar_mads.py report results/  (counts of record, R1 and R2; the exit status is 0 when every row is ok)")
r = subprocess.run([sys.executable, os.path.expanduser("~/w243/notes/black_universe/polar_mads.py"), "report", R + "/results"], capture_output=True, text=True)
print(r.stdout.rstrip()); print("exit %d" % r.returncode)
print("\n# growing modes: growth rate W (per b), W^2, e-folding time 1/W (R2 values; l = 2 at c = 1e-4 .. 5: none)")
for l in (1, 2):
    for fn in sorted(glob.glob(R + "/results/mads_l%d_*_R2.json" % l), key=lambda f: json.load(open(f))["c"]):
        o = json.load(open(fn))
        for w in o["roots"]:
            print("l = %d  c = %-7g W = %.10f  W^2 = %.8f  1/W = %.5f  W/c = %.4f" % (l, o["c"], w, w * w, 1 / w, w / o["c"]))
print("\n# orientation jumps (sign changes of D with |D| continuous, not counted), R1 and R2 (the start frames differ, so do the jumps)")
for l in (1, 2):
    for res in ("R1", "R2"):
        for fn in sorted(glob.glob(R + "/results/mads_l%d_*_%s.json" % (l, res)), key=lambda f: json.load(open(f))["c"]):
            o = json.load(open(fn))
            print("l = %d  %s  c = %-7g jumps at W = %s" % (l, res, o["c"], ", ".join("%.4f(|D|=%.3f)" % (j["W"], j["Dabs"]) for j in o["jumps"]) or "none"))
print("\n# supplementary members (l = 2, R1 only)")
for fn in sorted(glob.glob(R + "/results/extra_l2_*_R1.json")):
    o = json.load(open(fn)); print("l = 2  c = %g  n = %d  roots %s  jumps %d" % (o["c"], o["n_roots"], ["%.6f" % x for x in o["roots"]], len(o["jumps"])))
print("\n# S6 Chebyshev check (spec_l*_*.json): growing real eigenvalues (0.1 <= W <= 8) counted per resolution against the shooting roots of R2 in the same window; complex pairs present in both resolutions")
for fn in sorted(glob.glob(R + "/results/spec_l*.json"), key=lambda f: (json.load(open(f))["ell"], json.load(open(f))["c"])):
    o = json.load(open(fn)); ref = json.load(open(fn.replace("spec_l", "mads_l").replace(".json", "_R2.json")))
    cp = [complex(*e) for e in o["both"] if abs(e[1]) > 1e-6 * abs(complex(*e)) and e[1] > 0]
    inwin = [r for r in ref["roots"] if 0.1 <= r <= 8.0]
    print("l = %d  c = %-6g shooting %s; Chebyshev real S-A %s S-B %s; |dW|/W S-A %s S-B %s; real count %s; complex pairs in both resolutions: %s" % (
        o["ell"], o["c"], ["%.4f" % r for r in inwin], ["%.4f" % w for w in o["W_real_S-A"]], ["%.4f" % w for w in o["W_real_S-B"]], ["%.1e" % x for x in o.get("rel_S-A", [])], ["%.1e" % x for x in o.get("rel_S-B", [])],
        "equal" if len(o["W_real_S-A"]) == len(inwin) == len(o["W_real_S-B"]) else "DIFFERENT",
        ["%.3f%+.3fi" % (cmath.sqrt(z).real, cmath.sqrt(z).imag) for z in cp] or "none"))
cat(R + "/logs/spectral_exits.txt", "spectral exits (0: real count and rates within the declared tolerances)")
print("\n# refinement of the complex Chebyshev eigenvalues by complex shooting (Re W > 0, real rho), R1")
for fn in sorted(glob.glob(R + "/logs/refine_l*.out")):
    try:
        t = open(fn).read(); o = json.loads(t[:t.rindex("}") + 1])
        print("%s: root search from the Chebyshev value -> W = %.6f %+.6fi, converged %s, |D| = %.2e" % (os.path.basename(fn)[:-4], o["W"][0], o["W"][1], o["success"], o["D"]))
    except Exception as e:
        print(os.path.basename(fn)[:-4] + ": no result (420 s cap reached, `timeout` exit 124)")
cat(R + "/logs/refine_exits.txt", "refine exits")
cat(R + "/logs/limit_l2_rotated_both_ends.txt", "polar_mads.py limit 2, first version (both ends on the rotated contour), kept as record")
cat(R + "/logs/limit_l1_rotated_both_ends.txt", "polar_mads.py limit 1, first version (both ends on the rotated contour)")
cat(R + "/logs/limitdiag_l2.txt", "polar_mads.py limitdiag 2")
cat(R + "/logs/limitdiag_l1.txt", "polar_mads.py limitdiag 1")
cat(R + "/logs/limit_l2.txt", "polar_mads.py limit 2 (left on the real axis)")
cat(R + "/logs/limitreal_l2.txt", "polar_mads.py limitreal 2")
cat(R + "/logs/limitreal_l1.txt", "polar_mads.py limitreal 1")
cat(R + "/logs/xr_dependence.txt", "xr_dependence.txt: development check of the Chebyshev eigenvalue at W ~ 0.14 (l = 1, c = 0.1) against N and X_R (dev/xr_dependence.py); not a record run")
print("\n# controls (run_controls.sh, run_controls2.sh, run_spectral2.sh)")
cat(R + "/logs/controls_exits.txt")
for n in ("count_l1_c0.5_unmutated", "count_l2_c0.5_unmutated", "count_l2_L_sign", "count_l1_ads_flip", "count_l2_ads_flip", "count_l1_rmax"):
    fn = glob.glob(R + "/results/ctl_*.json")
for fn in sorted(glob.glob(R + "/results/ctl_l*.json")):
    o = json.load(open(fn)); print("%s: n = %d, roots %s, jumps %d, flagged dips %d" % (os.path.basename(fn), o["n_roots"], ["%.5f" % x for x in o["roots"]], len(o["jumps"]), sum(d["flagged"] for d in o["dips"])))
for n in ("check_ser_coef", "check_emit_coef", "derive_data_sign", "derive_kappa", "derive_ads_series", "limitreal_L_sign", "spectral_L_sign"):
    for ext in ("out", "err"):
        fn = R + "/logs/ctl_%s.%s" % (n, ext)
        if os.path.exists(fn):
            fails = [l[:170] for l in open(fn).read().splitlines() if l.startswith("FAIL")]
            if fails or ext == "out": print("%s: FAIL lines: %s" % (n, "; ".join(fails) if fails else "none"))

for fn in sorted(glob.glob(R + "/results/ctl_spec_l*.json")):
    o = json.load(open(fn))
    print("%s: Chebyshev real eigenvalues W: S-A %s, S-B %s; |dW|/W S-A %s S-B %s; complex pairs %d" % (os.path.basename(fn), ["%.4f" % w for w in o["W_real_S-A"]][:6], ["%.4f" % w for w in o["W_real_S-B"]][:6], o.get("rel_S-A"), o.get("rel_S-B"), o["n_complex"]))
