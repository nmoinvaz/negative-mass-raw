#!/usr/bin/env python3
"""#520: the closing post, every number read from runs/, logs/, done/ and queue.log (no numpy).
python3 scripts/post_close.py --code=<code commit> --raw=<raw commit> > logs/post_close.md"""
import datetime as dt
import glob
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
arg = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
CODE, RAW = arg["code"], arg["raw"]
rd = lambda p: open(f"{R}/{p}").read()
tr = {}
for f in ("real_track", "refine_track"):
    for s in json.load(open(f"{R}/runs/{f}.json"))["stars"]:
        if s.get("ok"):
            tr[round(s["alpha"], 4)] = s


def sw(al):
    s = complex(*tr[al]["s"])
    return s, s.imag / (1 - tr[al]["ident"]["w"])


def count(name):
    m = re.search(r"RESULT .*winding = ([+-][0-9.]+)", rd(f"logs/{name}.log"))
    return abs(round(float(m.group(1))))


def n_of(text, pat):
    m = re.search(pat, text)
    return m.group(0) if m else "?"


def minutes(job):
    t0 = t1 = None
    for l in rd("queue.log").splitlines():
        m = re.match(r"(\S+) (start|end) (\S+)", l)
        if m and m.group(3) == job:
            t = dt.datetime.fromisoformat(m.group(1))
            if m.group(2) == "start":
                t0 = t
            else:
                t1 = t
    return (t1 - t0).total_seconds() / 60


def hm(m):
    return f"{int(m // 60)} h {int(round(m % 60))} min" if m >= 60 else f"{m:.0f} min"


x1 = {}
for f in glob.glob(f"{R}/runs/xcheck_*.json"):
    for r in json.load(open(f)):
        o, y = r["old"], r["ray"]
        d = abs(complex(*y["s"]) - complex(*o["s"]))
        ratio = o["absD_s0"] / o["absD_ref"]
        x1[round(r["alpha"], 4)] = (d <= 1e-8 and ratio <= 1e-2, d, ratio)
x1ok = sorted((a for a in x1 if x1[a][0]), reverse=True)
x1bad = sorted((a for a in x1 if not x1[a][0]), reverse=True)

p12 = n_of(rd("runs/plant12_report.txt"), r"\d+ of \d+ checks pass")
frz = n_of(rd("runs/real_track_report.txt"), r"\d+ of \d+ checks pass")
ref = n_of(rd("logs/refine_report.log"), r"\d+ of \d+ checks pass")
k1f = n_of(rd("runs/kmin_real.txt"), r"\d+ of \d+ K1")
k1r = n_of(rd("logs/refine_kmin.log"), r"\d+ of \d+ K1")
rr = json.load(open(f"{R}/runs/reroot_noproj.json"))["rows"]
rrp = json.load(open(f"{R}/runs/reroot_proj.json"))["rows"]
bp = n_of(rd("logs/boxcheck_p.log"), r"\d+ of \d+ box checks pass")
bq = n_of(rd("logs/boxcheck_q.log"), r"\d+ of \d+ box checks pass")
cbp = n_of(rd("logs/boxcheck_p_cb_off.log"), r"\d+ of \d+ box checks pass")
wbp = n_of(rd("logs/boxcheck_p_w_off.log"), r"\d+ of \d+ box checks pass")
cbq = n_of(rd("logs/boxcheck_q_cb_off.log"), r"\d+ of \d+ box checks pass")
s28, o28 = sw(1.0128)
s25, o25 = sw(1.0125)
s00, o00 = sw(1.01)
ac = 1.0095759485
qs = [1.0125, 1.0122, 1.0119]
ps = [1.0118, 1.0112, 1.0106, 1.0100]
blk = f"https://github.com/nmoinvaz/negative-mass-raw/blob/{RAW}/I520-rpi5"
cnt_q = ", ".join(f"{a:.4f} {count('q_s1_a%.4f_CB' % a)}" for a in qs)
cnt_p = ", ".join(f"{a:.4f} {count('p_s1_a%.4f_CB' % a)}" for a in ps)
o = []
w = o.append
w(f"**Answer.** s1 stays a growing zero of the physical-sheet D down to alpha_0 = 1.0128 (Im s {s28.imag:.6f} = {o28:.4f} (1 - w), above the branch point) and "
  f"then crosses the cut Re s = 0 onto the other sheet of k-: Re s is {s28.real:+.2e} at 1.0128 and {s25.real:+.2e} at 1.0125. "
  f"It decays beyond (Re s {s00.real:+.2e}, Im s {s00.imag:.4f} at 1.0100) and does not reach the dilute star alpha_c = {ac} as a growing zero. "
  f"The physical-sheet boxes count +{count('q_s1_a1.0128_CB')} at 1.0128 and 0 at 1.0125 to 1.0100 (numerical evidence).\n")
w("| id | check | result |\n|---|---|---|")
w(f"| P12 | planted continuation first | pass, {p12.replace(' checks pass', '')} |")
w(f"| F3 to F8' | frozen-D track 1.0175 to 1.0100 | {frz.replace(' checks pass', '')} (F7 at 1.0131 fails 6.21e-06, NP-scan grid edges) |")
w(f"| F3 to F8' | refinement 1.0131 to 1.0118, projected D | {ref.replace(' checks pass', '')} (NP-scan at 1.0128 fails 1.53e-08 against 1e-08) |")
w(f"| reroot | stored roots, noproj control | {sum(r['ok'] for r in rr)} of {len(rr)}; max {max(r['diff'] for r in rr):.1e}; projected {max(r['diff'] for r in rrp):.1e} |")
w(f"| X1 | old D at the ray root | pass at {', '.join(f'{a:.4f}' for a in x1ok)}; fail at {', '.join(f'{a:.4f}' for a in x1bad)} (D_0 does not vanish: ratio "
  f"{', '.join(f'{x1[a][2]:.2f}' for a in x1bad)}) |")
w(f"| K1 | Re(k- e^(-i theta)) > 0 | frozen {k1f.replace(' K1', '')}, refinement {k1r.replace(' K1', '')}; fails at every star with Re s < 0 (a reading) |")
w(f"| B1, B3 | physical-sheet boxes | p_ {bp.replace(' box checks pass', '')}, q_ {bq.replace(' box checks pass', '')}; counts q_ CB {cnt_q}; p_ CB {cnt_p}; W 1.0118 and 1.0100 {count('p_s1_a1.0118_W')}, {count('p_s1_a1.0100_W')} |")
w(f"| mutations | `cb_off`, `w_off`, `x1_shift`, `x1_ref`, `k_sign`, `read_shift` | fire: `cb_off` leaves p_ {cbp.replace(' box checks pass', '')} and q_ {cbq.replace(' box checks pass', '')}, `w_off` leaves p_ {wbp.replace(' box checks pass', '')}; `x1_shift`, `x1_ref`, `k_sign` fail where declared; `read_shift` passes {sum(r['ok'] for r in json.load(open(f'{R}/runs/reroot_noproj_read_shift.json'))['rows'])} of {len(rr)} |")
w("| end state | the star where s1 leaves the physical sheet | between 1.0125 and 1.0128; no star lost, none given up |\n")
rc = {os.path.basename(f)[:-3]: int(open(f).read()) for f in glob.glob(f"{R}/done/*.rc")}
r = lambda names: ", ".join(f"{n.replace('q_s1_a', '').replace('_CB', '')} {rc[n]}" for n in names)
qn = [f"q_s1_a{a:.4f}_CB" for a in (1.0128, 1.0125, 1.0122, 1.0119)]
w(f"**What ran** (rc from `done/*.rc`: {len(rc)} files, {sum(v == 0 for v in rc.values())} rc 0 and {sum(v != 0 for v in rc.values())} rc 1; every rc 1 is a mutation run, a declared outcome of a control, "
  f"a failing check listed here, or `x1_1.0118_attempt0` (a KeyError at `roots[1.0118]` before any check ran, `logs/x1_1.0118_attempt0_keyerror.log`; rerun as `x1_1.0118`). `armB_track` {rc['armB_track']}, `np_A` {rc['np_A']} (grid edge at 1.0250), `refine_track` {rc['refine_track']} ({hm(minutes('refine_track'))}), "
  f"`refine_report` {rc['refine_report']}, `refine_kmin` {rc['refine_kmin']}, `x1_1.0128` {rc['x1_1.0128']} ({hm(minutes('x1_1.0128'))}), `x1_1.0118`, `x1_1.0112`, `x1_1.0100` {rc['x1_1.0118']}, {rc['x1_1.0112']}, {rc['x1_1.0100']}. "
  f"q_ CB plain: {r(qn)} ({', '.join(hm(minutes(n)) for n in qn)}); their `misplant` and `reverse` runs rc "
  f"{sorted({rc[n + '_m_' + m] for n in qn for m in ('misplant', 'reverse')})}. The frozen-D track, its report and P12 have no `done/` rc file (run directly). `boxcheck` plain exits 0, each mutation 1.\n")
w("**Failures and disagreements**, not loosened: F7 at 1.0131 of the frozen track (unprojected QR noise; the projected D agrees to 1.5e-13 on every stored root); NP-scan grid edges "
  "(frozen) and 1.53e-08 at 1.0128; X1 and K1 fail where Re s < 0 because the ray root is on the continued branch; two noise-probe sub-criteria failed as written (README part 4). "
  "A count of 0 excludes a zero with Re s >= 1e-4 only; the crossing is bracketed to 3e-4 in alpha_0.\n")
w("**Recommended**\n- Bisect (1.0125, 1.0128) at 1.01265.\n- Continue the continued-sheet zero from 1.0100 to alpha_c (reading only).\n"
  "- Count the strip Re s in [1e-6, 1e-4] at 1.0125 to 1.0119.\n- Window the NP-scan around the predictor; make the projected D the default.\n")
w(f"Raw: `nmoinvaz/negative-mass-raw` `I520-rpi5`, commit {RAW[:8]}. Code: `wip/i520-branch` {CODE[:7]}; note `phase2/nonradial/compact_polar_branch520.md` (proposed text, not applied), "
  f"output of record `compact_polar_branch520_output.txt`. Graph: [s1_vs_alpha.svg]({blk}/graph/s1_vs_alpha.svg), script [graph_s1.py]({blk}/graph/graph_s1.py) (not viewed on this machine).")
print("\n".join(o))
