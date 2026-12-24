#!/bin/bash
# writes notes/warp/locate_rounding_output.txt from the logs of this folder; exits with assemble.py's status (1: A1 or A2 fails)
cd "$(dirname "$0")"
OUT=${1:-locate_rounding_output.txt}
{
echo "# locate_rounding_output.txt: made by make_output.sh from negative-mass-raw I252-negative-mass-sprite1 (the logs named below)"
echo
echo "## 1. #206 reproduced (run_01, run_02, compare_206.py)"
grep -h "test result" run_01_reproduce_206_tests.log; cat run_01_reproduce_206_tests.rc
python3 compare_206.py run_02_reproduce_206_sweep.log; echo "compare_206.py exit $?"
echo
echo "## 2. planted checks P1 to P5, the planted cells, controls_fire (run_15) and the mutations (run_16, run_mutations.sh)"
grep -h "^test \|test result" run_15_planted_checks_final.log
cat run_16_mutations_final.log
echo
echo "## 3. the sweep of record (run_06, 3 shards of the 288 cells): assemble.py"
cat run_06_sweep_shard0.rc run_06_sweep_shard1.rc run_06_sweep_shard2.rc | tr '\n' ' '; echo
python3 assemble.py /tmp/_rec.txt run_06_sweep_shard*.log >/dev/null; rc=$?
cat /tmp/_rec.txt
echo "assemble.py exit $rc"
echo
echo "## 3b. assemble.py controls (run_13): a planted worse cell, a dropped cell, counts that do not sum"
cat run_13_assemble_controls.log
echo
echo "## 3c. the confidently wrong results of the record's gated columns: err of s / bar of s (an error of NaN: no truth)"
python3 - <<'PY'
import re, glob
for p in sorted(glob.glob("run_06_sweep_shard*.log")):
    for line in open(p):
        j = line.find("WRONG series=")
        if j < 0:
            continue
        m = re.match(r"WRONG series=(\w+) lane=(\w+) col=(\w+) seed (\d+): Some\(Out \{ kind: (\w+), model: (\w+), first: (\d+), degree: (\d+), err_s: (\S+), err_a: (\S+), bar_s: (\S+), bar_a: (\S+), radius: (\S+) \}\)", line[j:])
        if not m:
            continue
        s, l, c, seed, kind, model, first, deg, es, ea, bs, ba, rad = m.groups()
        if c in ("s6", "s4", "s2"):
            continue
        ratio = float(es) / float(bs)
        print(f"{s:3} {l:3} {c:3} seed {seed:>3} {kind} {model} first {first:>2} degree {deg} err_s {float(es):.3e} bar_s {float(bs):.3e} err/bar {ratio:.2f} bar_alpha {float(ba):.3g} radius {float(rad):.4g}")
PY
echo
echo "## 4. D1: 1000 more seeds (101 ... 1100): run_08 (f64), run_09 (double-double), run_10 (quad-double, column a only)"
cat run_08*.rc run_09*.rc run_10*.rc | tr '\n' ' '; echo
python3 diag_summary.py d1 run_08*.log run_09*.log run_10*.log
echo
echo "## 4b. D1 per-draw view: a draw (series, lane, seed) counts once however many columns it is wrong in"
python3 - <<'PY'
import re, glob, collections
pat = re.compile(r"(\w+)=(\[[^\]]*\]|\S+)")
d = collections.defaultdict(set); n = collections.Counter()
for p in sorted(glob.glob("run_08*.log") + glob.glob("run_09*.log") + glob.glob("run_10*.log")):
    for line in open(p):
        j = line.find("CELL series=")
        if j < 0: continue
        c = dict(pat.findall(line[j + 5:]))
        if c["gated"] != "1" or c["series"][0] != "W": continue
        for s in eval(c["wrong_seeds"]): d[(c["lane"], c["series"])].add(s)
for lane in ("F64", "Dd", "Qd"):
    tot = sum(len(v) for (l, s), v in d.items() if l == lane)
    nser = 6
    print(f"{lane}: {tot} distinct wrong draws of {nser * 1000} (6 weak series x 1000 seeds): {100.0 * tot / (nser * 1000):.2f}%")
PY
echo
echo "## 4c. D1: every resolved result of a series with no singularity (E1 to E3, N0), all columns of the diagnostic runs"
python3 - <<'PY'
import re, glob
for p in sorted(glob.glob("run_08*.log") + glob.glob("run_09*.log") + glob.glob("run_10*.log")):
    for line in open(p):
        j = line.find("WRONG series=")
        if j < 0 or line[j + 13] not in "EN":
            continue
        m = re.match(r"WRONG series=(\w+) lane=(\w+) col=(\w+) seed (\d+): Some\(Out \{ kind: (\w+), model: (\w+), first: (\d+), degree: (\d+), err_s: (\S+), err_a: (\S+), bar_s: (\S+), bar_a: (\S+), radius: (\S+) \}\)", line[j:])
        s, l, c, seed, kind, model, first, deg, es, ea, bs, ba, rad = m.groups()
        print(f"{s:3} {l:3} {c:3} seed {seed:>4} {kind} {model} first {first:>2} degree {deg} bar_s {float(bs):.3e} radius {float(rad):.4g} bar_s/radius {float(bs)/float(rad):.4f} bar_alpha {float(ba):.3g}")
PY
echo
echo "## 5. D2: delta = 3e-2, 1e-1, 3e-1, 1 (run_11 f64 and double-double, run_12 quad-double): unresolved/right/wrong/none per cell"
cat run_11*.rc run_12*.rc | tr '\n' ' '; echo
python3 diag_summary.py d2 run_11*.log run_12*.log
echo
echo "## 6. final binary on the record's cells (run_17): the same counts"
grep -h "CELL" run_17*.log | sed 's/^test rounding_sweep ... //' | sed 's/ delta=[^ ]* gated=[0-9]//' | cut -c1-210
echo
echo "## 7. fmt and clippy (run_14)"
grep -h "exit" run_14_fmt_clippy.log
echo
echo "## 8. the chance that a cell of 100 seeds breaks the rule (2 or more wrong of 100) at a wrong rate p"
python3 - <<'PY'
from math import comb
for p in (0.003, 0.0043, 0.009, 0.01):
    ok = sum(comb(100, k) * p**k * (1 - p)**(100 - k) for k in (0, 1))
    print(f"p = {p}: chance of 2 or more wrong of 100 = {1 - ok:.3f}")
PY
} > "$OUT"
python3 assemble.py /tmp/_rec2.txt run_06_sweep_shard*.log >/dev/null
exit $?
