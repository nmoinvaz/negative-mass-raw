"""Writes the closing comment for #517 to stdout. Every number comes from a file of this folder (logs, runs, done, queue.log).
Usage: python3 scripts/post_close.py --branch=<branch commit> --raw=<raw commit that holds the logs> [--output=<output of record>] > logs/close_post.md"""
import datetime
import glob
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
BRANCH, RAWC = opts["branch"], opts["raw"]
OUT = os.path.expanduser(opts.get("output", "~/Source/negative-mass-i517/phase2/nonradial/compact_polar_restart517_output.txt"))


def rd(name):
    return open(f"{R}/{name}").read()


def check(log, cid, pat=""):
    """the first PASS/FAIL line of check `cid` (matching `pat`) in a log text: (True/False, line)"""
    for line in log.splitlines():
        m = re.match(rf"(PASS|FAIL)\s+{re.escape(cid)}(?=\s)(.*)", line)
        if m and re.search(pat, line):
            return m[1] == "PASS", line
    raise KeyError(f"{cid} {pat}")


def status(ok):
    return "pass" if ok else "**FAIL**"


def last_count(text, what):
    m = re.findall(rf"(\d+) of (\d+) {what}", text)
    return m[-1]


tr = json.load(open(f"{R}/runs/down_s1.json"))
acc = sorted((a for a in tr["attempts"] if a.get("ok") and not a.get("start")), key=lambda a: -a["alpha"])
last = next(a for a in acc if abs(a["alpha"] - tr["reached"]) < 1e-9)
rej = {round(a["alpha"], 4): a for a in tr["attempts"] if not a.get("ok")}
giv = next(a for a in tr["attempts"] if a.get("status") == "timeout")
rep, box, dil = rd("logs/track_s1_report.log"), rd("logs/track_s1_boxcheck.txt"), rd("logs/dilute_read.txt")
s1r, swr, dg = rd("logs/step1_read.txt"), rd("logs/sweep_read.txt"), rd("logs/diag_threshold.txt")
p11, rs2, rs1, s1055 = rd("logs/dev_P11_report.log"), rd("logs/dev_rs2.log"), rd("logs/dev_rs.log"), rd("logs/dev_s1055_report.log")
w, wl = last["ident"]["w"], giv["ident"]["w"]

# the diagnostic log
cross23 = float(re.search(r"crosses 0\.23 between .*?linear interpolation ([\d.]+)", dg)[1])
meet1w = float(re.search(r"meets Im s = 1 - w at alpha_0 = ([\d.]+)", dg)[1])
meetwin = float(re.search(r"meets Im s = window 0\.88 \(1 - w\) at alpha_0 = ([\d.]+)", dg)[1])
dil_row = re.search(r"^\s+1\.0095759\d+\s+(\S+)\s+(\S+)\s+(\S+)\s+", dg, re.M)
pred_im_dil, omw_dil = float(dil_row[2]), float(dil_row[3])
k_giv = int(re.search(r"^\s+1\.0125\s+s = .*?40/Re k_- =\s+(\d+)\s*$", dg, re.M)[1])
k_acc = [int(x) for x in re.findall(r"^\s+1\.0[1-5]\d+\s+s = .*?40/Re k_- =\s+(\d+)\s*$", dg, re.M) if int(x) < 1000]

# counts
cnt = {k: int(float(v)) for k, v in re.findall(r"S1 (\S+) on \S+,.*?: count (-?[\d.]+)", s1r)}
sw = eval(re.search(r"counts (\{.*\})", swr)[1])
swm = {m: re.search(r"(\d+) of (\d+) sweep checks pass", rd(f"logs/sweep_read_m_{m}.txt")) for m in ("sum_off", "pc_off", "tile_off")}
swfail = {m: re.findall(r"^FAIL\s+(SW\d)", rd(f"logs/sweep_read_m_{m}.txt"), re.M) for m in swm}
nz = {k: v for k, v in sw.items() if v and k not in ("PC", "ALL")}
t02 = next(iter(nz))
npass, ntot = re.search(r"(\d+) of (\d+) checks pass", rep).groups()
scan_fail = re.search(r"FAIL\s+NP-scan.*?failing: (.*)", rep)[1].strip()
scan_stars = re.findall(r"(1\.\d{4}):", scan_fail)
fitq = re.search(r"NP-fit .*?: (\d+) qualifying rounds .*?, (\d+) excluded", rep)
f7 = [float(x) for x in re.findall(r"PASS\s+F7 s1 \S+ variants: spread (\S+)", rep)]
f7_1055 = re.search(r"F7 s1 1\.0550 variants: spread (\S+)", rep)[1]
ratios1 = re.findall(r"RS RC\d alpha_0 [\d.]+: ratios \[\(1, ([\d.]+)\)", rs1)
p11_n = last_count(p11, "checks pass")
rs2_n = last_count(rs2, "restart checks pass")

# exit codes and times
rc = {os.path.basename(f)[:-3]: int(open(f).read().split()[0]) for f in glob.glob(f"{R}/done/*.rc")}
q = open(f"{R}/queue.log").read()


def span(name):
    a = re.search(rf"^(\S+) start {re.escape(name)} ", q, re.M)[1]
    b = re.search(rf"^(\S+) end {re.escape(name)} rc=", q, re.M)[1]
    return datetime.datetime.fromisoformat(a), datetime.datetime.fromisoformat(b)


t0, t1 = span("track_s1")
sw0 = min(span(n)[0] for n in rc if re.fullmatch(r"sw_\w+", n) and not n.endswith(("misplant", "reverse")))
sw1 = max(span(n)[1] for n in rc if re.fullmatch(r"sw_\w+", n) and not n.endswith(("misplant", "reverse")))


def grp(pat, ctl=False):
    names = [n for n in rc if re.fullmatch(pat, n) and n.endswith(("_m_misplant", "_m_reverse")) == ctl]
    return len(names), sorted(set(rc[n] for n in names))


s1j, s1c = grp(r"s1_\w+\.?\d*(_m_\w+)?"), grp(r"s1_\w+\.?\d*(_m_\w+)?", True)
cbj = grp(r"on_s1_a[\d.]+_CB")
swj, swc = grp(r"sw_\w+"), grp(r"sw_\w+", True)
fmt = lambda codes: "rc " + "/".join(map(str, codes))
readers = {}
for blk in open(OUT).read().split("\n$ ")[1:]:
    cmd, code = blk.split("\n", 1)[0], re.search(r"\(exit code (\d+)\)", blk)
    for key, pat in (("step1", r"^\$PY compact_polar_restart517\.py step1$"), ("report", r"^\$PY compact_polar_restart517\.py report --tracks=\$R517/runs/down_s1\.json$"),
                     ("boxcheck", r"^\$PY compact_polar_restart517\.py boxcheck --tracks=\$R517/runs/down_s1\.json$"), ("dilute", r"^\$PY compact_polar_restart517\.py dilute --root=\S+ --track=\$R517/runs/down_s1\.json$"),
                     ("sweep", r"^\$PY compact_polar_restart517\.py sweep --track=\$R517/runs/down_s1\.json$"), ("diag", r"^\$PY \$R517/scripts/diag_threshold\.py ")):
        if re.match(pat, cmd) and code:
            readers[key] = int(code[1])
assert len(readers) == 6, readers
p11max = max(a["ratio"] for a in json.load(open(f"{R}/dev/dev_P11.json"))["attempts"] if a.get("ok") and not a.get("start"))
kre = re.search(r"^\s+1\.0125\s+s = .*?k_- = (\S+) ", dg, re.M)[1]
p1055 = next(a for a in tr["attempts"] if abs(a["alpha"] - 1.055) < 1e-9 and a.get("ok"))
inln2 = "inside" if -1e-4 < p1055["s"][0] < 5e-4 and 0.0885 < p1055["s"][1] < 0.0910 else "OUTSIDE"
dilc = eval(re.search(r"counts (\{.*\})", dil)[1])

step_ok = re.search(r"(\d+) of (\d+) step-1 checks pass", s1r)
b_ok = last_count(box, "box checks pass")
d_ok = last_count(dil, "dilute checks pass")
sw_ok = last_count(swr, "sweep checks pass")
fF3, fF6, fF8, fT1, fP8 = (check(rep, c)[0] for c in ("F3", "F6", "F8", "T1'", "P8"))
fF4, fF5, fNPs, fNPf = (check(rep, c)[0] for c in ("F4", "F5", "NP-scan", "NP-fit"))
f7ok = len(f7) == len(acc) and not re.search(r"^FAIL\s+F7 ", rep, re.M)
st = last["s"]

print(f"""Closing report for #517 (rpi5; code `compact_polar_restart517.py` on `wip/i517-restart` {BRANCH}; raw `I517-rpi5` at {RAWC}). Every measured number below is generated from the raw logs by `scripts/post_close.py` (declared constants such as the bars and the 7200 s limit are quoted from the README). All results are numerical evidence from the single determinant D of #6's `polar_solver`.

**Answer.** s1 restarts at alpha_0 = 1.0550 {inln2} #512's `ln2` and follows to alpha_0 = {last['alpha']:.4f} (s = {st[0]:+.4e} {st[1]:+.6f}i; {len(acc)} accepted stars, each CB box counting +1, F7 spread at most {max(f7):.2e}); the next star 1.0125 is given up at the 7200 s limit, so the dilute star is not reached (F4 and F5 fail). The accepted Im s1 crosses 0.23, the top edge of #5's boxes, at alpha_0 = {cross23:.4f}, before the dilute star, so by extrapolation s1 lies outside #5's `n1_l2` and `n3_l2` there and #5's count of 0 is not in conflict, not confirmed either (s1 is not tracked to the dilute star; the quadratic predictor gives Im s1 = {pred_im_dil:.3f} there against 1 - w = {omw_dil:.4f}). The box sweep at {last['alpha']:.4f} (Re -1e-2 to 0.1, Im 0.01 to 0.23) counts {sw['ALL']:+d} in `ALL`, all in tile `{t02}` (Re -1e-2 to -1e-3, Im 0.12 to 0.23): a zero of D that is not s1 and is not identified.

**Acceptance** (each declared in `README.md` before the runs; the checks are listed with what they read):

| id | check | result | status |
|---|---|---|---|
| P11 | planted restart (predictor, scan, secant, step rule, stars, window, exact end), run before any real track | {p11_n[0]} of {p11_n[1]} | pass |
| RS | scan-and-fit from s1 +- (2e-6 + 1e-3i) at 1.0575 and 1.08 returns #512's s1 | {rs2_n[0]} of {rs2_n[1]} (after the NP-fit amendment) | pass |
| S1, S2 | step-1 boxes with `misplant` and `reverse`; `PC_a1.0800` counts 1 | {step_ok[1]} of {step_ok[2]}; counts PC {cnt['PC_a1.0800']}, `A` at 1.0550 {cnt['A_a1.0550']}, `A` at 1.0800 {cnt['A_a1.0800']} | pass |
| F7 | the root at 1.0550 and every later star: 8 variants | spread {f7_1055} at 1.0550; max {max(f7):.2e} over {len(f7)} stars (bar 1e-8) | {status(f7ok)} |
| T1', F3, F6, F8, P8 | anchor re-solved, window rule, star identity, window guard, predictor start | all pass | {status(all((fT1, fF3, fF6, fF8, fP8)))} |
| F4 | reaches 1.0095759485 | reached {tr['reached']} | {status(fF4)} |
| F5 | no star given up at the limit | given up at {tr['given_up_at']} ({tr['reason']}) | {status(fF5)} |
| NP-scan | the secant moves the scan's estimate by at most 1e-8 | fails at {len(scan_stars)} of {re.search(r"(\d+) scanned stars", rep)[1]} scanned stars ({', '.join(scan_stars)}: grid edge) | {status(fNPs)} |
| NP-fit | the model lands at most 0.5 times as far from the root as its grid point | {fitq[1]} qualifying rounds, {fitq[2]} excluded by the amendment | {status(fNPf)} |
| `report` | all checks of the track | {npass} of {ntot} | {int(ntot) - int(npass)} fail |
| B1 | CB box at every accepted star: rc 0, count 1, planted difference 1 | {b_ok[0]} of {b_ok[1]} | pass |
| B3, B6 | #5's `n1_l2`, `n3_l2` (own star and chain star): planted, misplant, #5's count reproduced | {d_ok[0]} of {d_ok[1]}; counts {', '.join(f'{k} {v}' for k, v in dilc.items())} | pass |
| B4 | tracked s1 at the dilute star lies in a box of #5 that counted >= 1 | not evaluated: the track does not reach the dilute star | - |
| SW1-SW4 | sweep: every box and control; tile sum = `ALL`; `PC` counts the root; the root's tile (skipped: the root lies outside the region) | {sw_ok[0]} of {sw_ok[1]}; tiles {', '.join(f'{k} {v}' for k, v in sw.items() if k.startswith('t'))}; `PC` {sw['PC']}, `ALL` {sw['ALL']} | pass |

**What ran** (exit codes of the queue; a nonzero code of a control run is the declared outcome):

| job | count | exit codes |
|---|---|---|
| step-1 boxes (`s1_*`) | {s1j[0]} | {fmt(s1j[1])} |
| their `misplant` and `reverse` controls | {s1c[0]} | {fmt(s1c[1])} (declared) |
| `track_s1` (detached, {t0:%m-%d %H:%M} to {t1:%H:%M}, {(t1 - t0).total_seconds() / 3600:.1f} h wall, 7200 s of it the 1.0125 limit) | 1 | {fmt([rc['track_s1']])} |
| `track_s1_report` | 1 | {fmt([rc['track_s1_report']])} (F4, F5, NP-scan fail) |
| CB boxes (`on_s1_*_CB`) | {cbj[0]} | {fmt(cbj[1])} |
| sweep boxes (`sw_*`, {sw0:%H:%M} to {sw1:%H:%M}) | {swj[0]} | {fmt(swj[1])} |
| their `misplant` and `reverse` controls | {swc[0]} | {fmt(swc[1])} (declared) |
| readers on the real logs (`compact_polar_restart517_output.txt`): `step1`, `report`, `boxcheck`, `dilute`, `sweep`, `diag_threshold.py` | 6 | rc {readers['step1']}, {readers['report']}, {readers['boxcheck']}, {readers['dilute']}, {readers['sweep']}, {readers['diag']} |

Raw output: `I517-rpi5` of negative-mass-raw at {RAWC} (logs, `done/*.rc`, track `runs/down_s1.json`, development runs in `dev/`). Output of record and note: `compact_polar_restart517_output.txt` and `compact_polar_restart517.md` on the branch ({BRANCH}); graph `compact_polar_restart517.svg`.

**Failures and disagreements.**
- F4 fails: the track ends at {tr['reached']}, {last['alpha'] - 1.0095759485:.4f} above the dilute star. F5 fails: 1.0125 given up at 7200 s, the record has {giv['nD']} secant evaluations and no scan. NP-scan fails at {', '.join(scan_stars)}: the scan stopped on the edge of its grid, and the secant then converged to the root (accepted, F7 spread at most {max(f7):.2e}). My reading, not tested: the quadratic predictor's start was further from the root than the scan's grid reaches.
- Two starts were rejected: 1.0200 (secant ended at {rej[1.02]['s'][0]:+.3e} {rej[1.02]['s'][1]:+.4f}i, {rej[1.02]['reason']}) and 1.0150 ({rej[1.015]['reason']}, {rej[1.015]['s'][0]:+.3e} {rej[1.015]['s'][1]:+.4f}i). The step halved after each; 1.0200 and 1.0175 were accepted from the shorter step. These end points are not the tracked root and are not identified.
- Diagnosis of the 1.0125 timeout is a hypothesis, not a measurement (no D evaluation was timed there). The branch point of k_- is s = i (1 - w): the quadratic predictor meets Im s = 1 - w at alpha_0 = {meet1w:.4f} and the window 0.88 (1 - w) at {meetwin:.4f}. At the 1.0125 guess Re k_- = {float(kre):.1e}, so winding2's fixed start radius 40 / Re k_- is {k_giv} against {min(k_acc)} to {max(k_acc)} at the accepted stars.
- The sweep's net +1 in `{t02}` is not s1: s1 lies outside the region (Im {st[1]:.3f} > 0.23). It may be the Re s < 0 zero near -8.7e-3 + 0.118i of step 1 (count +1 at 1.0550 and 1.0800), but that is not tracked or identified. A winding is signed: it does not exclude a cancelling pair.
- Amendment made after development data (bar unchanged): `02131ae` judged NP-fit on every round; round 1 of RS failed it at ratios {', '.join(ratios1)} (4 of 4 starts), so `fb8adce` counts a round only if its grid point is at least 3 residuals from the root. Declared in part 2 of the README before the step-1 counts and the track of record.
- The ETA in my plan post was too optimistic: it assumed equal cost per star; the track took {(t1 - t0).total_seconds() / 3600:.1f} h because 1.0125 hit the 2 h limit.
- Controls that were inert and what replaced them: `no_window` changes nothing on any track here (the largest step ratio on the planted track is {p11max:.1f} against the rule's 10); F3's control is an edited track (`dev_P11_edit_f3_report` fails F3). `tile_off` is inert on the real logs (SW4 is skipped because s1 lies outside the region; {swm['tile_off'][1]} of {swm['tile_off'][2]} still pass); its control is the synthetic `dev/fake_sw_*` set. `sum_off` fires {', '.join(swfail['sum_off'])} and `pc_off` fires {', '.join(swfail['pc_off'])} on the real logs. `variant_noop` was measured by two development runs on the real 1.0550 star (`dev_s1055*`), which read D there before the step-1 counts; they are not of record.
- `report` crashed on an anchor-only development track (`logs/superseded/`, kept; fixed in the code of record) and on a track file written before the track finished (`KeyError: 'reached'`, `logs/track_s1_partial_1.0550.txt`, kept; in imported code, not fixed). The report of record reads the finished track.

**Recommended tasks.**
1. Track the Re s < 0 zero of tile `{t02}` in alpha_0 (1.0175 up to 1.0550) and compare it with step-1 box `A` (count +1 at 1.0550 and 1.0800): decides whether they are one zero.
2. Time one D evaluation at the 1.0125 guess and at 1.0150, then continue s1 past Im s = 1 - w (alpha_0 below {meet1w:.4f}) with a start radius that does not scale as 40 / Re k_- (or on the other sheet of k_-). A method change, not a parameter change.
3. Repeat the steps 1.0300 to 1.0200 with a smaller step or a cubic predictor, to test whether the scan then stays inside its grid and NP-scan passes.
4. Decide #5's count at the dilute star by a route that does not extrapolate s1 (an independent code, as #501 is), since this track extrapolates Im s1 = {pred_im_dil:.3f} there, past 1 - w = {omw_dil:.4f}.

Issue left open for review.""")
