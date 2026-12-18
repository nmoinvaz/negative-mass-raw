import sys, tempfile, math
sys.path.insert(0, "/tmp/claude-1000/s/171777348423/scratchpad/dev")
import report_proto as rpt
import admix_report as rp
import admix_analyze as an
td = tempfile.mkdtemp(prefix="admix_rates_")
gam = an.REF[2]["gamma"]
def trial(seed, gfac):
    # B = 0 control and one B = 0.08 pair; the B > 0 gamma scaled by gfac
    s_true = 2 * abs(an.REF[2]["mu"]) * gam
    paths = []
    for iB, B in enumerate((0.0, 0.08)):
        for idx, dx in enumerate((1e-4, 5e-5)):
            g = gam * (gfac if B > 0 else 1.0)
            p = f"{td}/B{B:g}_dx{dx:g}_s{seed}_{gfac}.jsonl"
            rpt.synth_file(p, B, dx, g, an.REF[2]["Delta"], s_true, 0.3 + B, seed=1000 * seed + 10 * iB + idx)
            paths.append(p)
    res, _ = rp.evaluate(rp.load_runs(paths, 2), 2)
    return {k: v["verdict"] for k, v in res.items()}
N = 100
for gfac in (1.0, 1.01, 1.02, 1.05):
    cnt = {k: 0 for k in ("R1", "R2", "R3", "R4")}
    for s in range(N):
        v = trial(s, gfac)
        for k in cnt:
            cnt[k] += v[k] == "NOT MET"
    print(f"gamma(B>0) x {gfac}: NOT MET counts over {N} seeds: {cnt}", flush=True)
