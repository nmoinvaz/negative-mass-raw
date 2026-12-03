#!/bin/bash
# #527: collates the output of record from the files of this folder (no number is typed here).
# Run from the raw folder: bash scripts/record527.sh > $NR/compact_polar_cross527_output.txt
set -u
cd "$(dirname "$0")/.." || exit 1
sec() { printf '\n==== %s ====\n' "$1"; }
rc() { cat "done/$1.rc" 2>/dev/null || echo "none"; }
chk() { cut -c1-210 "$@" | grep -E "^(PASS|FAIL|[0-9]+ of [0-9]+|D2 |polish from|  class|planted restart|s = )"; }
sec "star identity S0 (logs/star_S0.log, rc $(rc star_S0)) and its star_label mutation (rc $(rc star_S0_m_star_label))"; chk logs/star_S0.log logs/star_S0_m_star_label.log
sec "planted restart with the scan (rc $(rc plant_pos) / $(rc plant_neg)) and its mutations"; chk logs/plant_pos.log logs/plant_neg.log logs/plant_pos_m_fit_sign.log logs/plant_pos_m_plant_sign.log logs/plant_pos_m_predict_sign.log logs/plant_pos_m_scan_stop.log
sec "the real restart at 1.01265 with the scan (logs/real527.log, rc $(rc real527))"; tail -12 logs/real527.log | cut -c1-210
sec "planted noscan restart, the polish's control (rc $(rc plantn_pos) / $(rc plantn_neg) / mutations $(rc plantn_pos_m_start_other) $(rc plantn_pos_m_plant_sign) $(rc plantn_pos_m_box_off))"
chk logs/plantn_pos.log logs/plantn_neg.log logs/plantn_pos_m_start_other.log logs/plantn_pos_m_plant_sign.log logs/plantn_pos_m_box_off.log
sec "strip boxes 1e-6 <= Re s <= 1e-4 at 1.0125, 1.0122, 1.0119 (logs/strip_a*.log), S1 and their mutations"
for a in 1.0125 1.0122 1.0119; do for m in "" _m_misplant _m_reverse; do echo "-- strip_a$a$m rc $(rc strip_a$a$m)"; grep -E "winding =|^PASS|^FAIL|planted" logs/strip_a$a$m.log | cut -c1-210 | tail -4; done; done
sec "localization boxes locR, locL and the bisection (logs/locR*.log, logs/locL*.log)"
for b in locL_a1.01265 locR_a1.01265 locR-A_a1.01265 locR-B_a1.01265 locR-BA_a1.01265 locR-BB_a1.01265; do for m in "" _m_misplant _m_reverse; do echo "-- $b$m rc $(rc $b$m)"; grep -E "winding =|^PASS|^FAIL" logs/$b$m.log | cut -c1-210 | tail -3; done; done
sec "check summaries: stripcheck S1, loccheck L0/L1, biscount B1 and its sum_off mutation (logs/stripcheck527.log, loccheck527.log, biscount527*.log)"
for f in logs/stripcheck527.log logs/loccheck527.log logs/biscount527.log logs/biscount527_m_sum_off.log; do echo "-- $f"; cut -c1-120 "$f"; done
sec "moment checks M0-M3 on the five locR boxes (logs/moment527.log) and mutations reverse, misplant"; chk logs/moment527.log logs/moment527_m_reverse.log logs/moment527_m_misplant.log
sec "moment checks on the development box (no zero) and mutations"; chk logs/moment_dev.log logs/moment_dev_m_reverse.log logs/moment_dev_m_misplant.log
sec "polish at 1.01265 from locR-BA and the 11 variants (logs/polish527.log, rc $(rc polish527))"; cut -c1-230 logs/polish527.log
sec "momentdiag D1-D3 with the polished root (logs/momentdiag527.log) and mutation z0_off"; cut -c1-230 logs/momentdiag527.log; grep -E "^(PASS|FAIL|[0-9]+ of|z0)" logs/momentdiag527_m_z0_off.log | cut -c1-200
sec "polish --recheck and its box_off mutation (logs/polish527_recheck.log, polish527_m_box_off.log; the crash of the first box_off run is kept in polish527_m_box_off_keyerror.log)"
for f in logs/polish527_recheck.log logs/polish527_m_box_off.log; do echo "-- $f"; grep -E "^(PASS|FAIL|[0-9]+ of)" "$f" | cut -c1-230; done; echo "-- keyerror log, last line"; tail -1 logs/polish527_m_box_off_keyerror.log
sec "X1: the old D vanishes at the ray root (logs/x1_1.01265*.log)"; for f in logs/x1_1.01265.log logs/x1_1.01265_x1_shift.log logs/x1_1.01265_x1_ref.log; do echo "-- $f"; grep -E "^(PASS|FAIL|[0-9]+ of|alpha_0|    old D)" "$f" | cut -c1-230; done
sec "bracket (logs/bracket527.log)"; cat logs/bracket527.log
sec "jobs: wall time and exit status from queue.log (a job started under another list file shares the file)"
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
sec "graph table (graph/graph_cross527.py prints the plotted numbers; the svg is not rewritten here)"
python3 graph/graph_cross527.py --out=/dev/null | grep -v '^wrote' | cut -c1-230
