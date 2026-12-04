#!/bin/bash
# #539: collates the output of record from the files of this folder (no number is typed here).
# Run from anywhere: bash scripts/record539.sh > $NR/compact_polar_moment539_output.txt
set -u
cd "$(dirname "$0")/.." || exit 1
sec() { printf '\n==== %s ====\n' "$1"; }
rc() { cat "done/$1.rc" 2>/dev/null || echo "not recorded (foreground run)"; }
chk() { cut -c1-260 "$@" 2>/dev/null | grep -E "^(PASS|FAIL|[0-9]+ of [0-9]+)"; }
# one line per log: exit status, the "N of M" line, the ids of the failing checks
muts() {  # prefix, then mutation names ("" = plain)
  pre=$1; shift
  for m in "$@"; do
    f="logs/${pre}${m:+_$m}.log"; [ -f "$f" ] || continue
    printf -- '-- %-34s rc %-4s %s ; failing: %s\n' "${pre}${m:+_$m}" "$(rc ${pre}${m:+_$m})" "$(grep -E '^[0-9]+ of' $f | tail -n 1 | cut -c1-90)" \
      "$(grep -E '^FAIL' $f | sed -E 's/^FAIL  ([A-Za-z0-9]+).*/\1/' | tr '\n' ' ')"
  done
}
sec "planted moment checks (compact_polar_moment539.py planted): plain"; chk logs/planted539_none.log
sec "planted: mutations"; muts planted539 change_h drop_factor corr_off coarse_nodes reverse z_off stride_off
sec "run 0 of the real boxes, P-B and P-N (logs/real539_none.log; the R4 and ACC labels of this run print as declared after a fix, see the note)"; chk logs/real539_none.log
sec "run 0: mutations"; muts real539 rate_off g_const old_off lg_off lg_90 z0_off reverse stride_off corr_off
sec "reproducibility of the real boxes across the change of mom to complex q (scripts/repro539.py; mutation perturb)"; cat logs/repro539.log logs/repro539_perturb.log 2>/dev/null
sec "descriptive tables (not checks): logs/describe539_v2.log"; cut -c1-260 logs/describe539_v2.log 2>/dev/null
sec "asymptotic form of the remainder (logs/asym539.log, rc $(rc asym539))"; cut -c1-260 logs/asym539.log 2>/dev/null
sec "P-X planted (X0): run 1, gl integrator (planted539x), run 2, composite integrator (planted539y)"
for n in planted539x_none planted539x_x_sign planted539y_none planted539y_x_sign; do echo "-- $n rc $(rc $n)"; chk logs/$n.log; done
sec "P-X run 1 (addendum 2): real boxes, 48 against 32 point Gauss-Legendre (logs/real539x_*.log)"
chk logs/real539x_none.log
muts real539x none x_off x_sign x_c80 corr_off
sec "X0b diagnosis on strip 1.0125 (logs/x0b_diag539.log, first 6 nodes) and development of the composite integrator (dev/comp_dev539.log)"
head -n 6 logs/x0b_diag539.log 2>/dev/null; cut -c1-200 dev/comp_dev539.log 2>/dev/null
sec "P-X run 2 (addendum 3): real boxes, dyadic panels, 12 against 16 points (logs/real539y_*.log)"
chk logs/real539y_none.log
muts real539y none x_off x_sign x_c80 corr_off quad_coarse
sec "run 2 per box: ratio |Delta_X| / obs, angle, corrected error (the P-X lines of logs/real539y_none.log)"
grep -E "P-X:" logs/real539y_none.log | sed -E 's/Itil Re [^;]*max/max/' | cut -c1-330
sec "fallback (addendum 4): development runs dev/fb539_dev_*.log"
for f in dev/fb539_dev_*.log; do echo "-- $f"; grep -E "^(F1|F2|first|s = |the first|PASS|FAIL|[0-9]+ of)" "$f" | cut -c1-250; done 2>/dev/null
sec "fallback (addendum 4): official runs logs/fb539_*.log"
for n in fb539_real fb539_real_start_other fb539_real_start_raw fb539_plant_down fb539_plant_down_fb_off fb539_plant_down_start_other fb539_plant_down_start_raw fb539_plant_up; do
  [ -f logs/$n.log ] || continue; echo "-- $n rc $(rc $n)"; grep -E "^(F1|F2|first|s = |the first|PASS|FAIL|[0-9]+ of)" logs/$n.log | cut -c1-250
done
sec "fallback: comparison F3 (logs/fb539_compare.log, logs/fb539_compare_same.log)"
for n in fb539_compare fb539_compare_same; do [ -f logs/$n.log ] && { echo "-- $n"; cut -c1-250 logs/$n.log; }; done
sec "jobs: wall time and exit status from queue.log (the by-hand and systemd runs are not in it; their wall time is in the logs)"
python3 - <<'PYEOF'
import re, datetime as dt
st, rows = {}, []
for l in open("queue.log"):
    m = re.match(r"(\S+) start (\S+)", l)
    if m:
        st[m.group(2)] = dt.datetime.fromisoformat(m.group(1))
        continue
    m = re.match(r"(\S+) end (\S+) rc=(\d+)", l)
    if m and m.group(2) in st:
        rows.append((m.group(2), int(m.group(3)), (dt.datetime.fromisoformat(m.group(1)) - st[m.group(2)]).total_seconds()))
print(f"{len(rows)} jobs; {'name':36s} {'rc':>3s} {'wall (min)':>10s}")
for n, rc_, w in rows:
    print(f"{'':9s}  {n:36s} {rc_:3d} {w / 60:10.1f}")
PYEOF
sec "per-box ratios behind graph/ratios539.svg (python3 graph/graph_ratios539.py)"; python3 graph/graph_ratios539.py 2>&1 | grep -v "^wrote"
