#!/bin/bash
# #538: collates the output of record from the files of this folder (no number is typed here).
# Run from the raw folder: bash scripts/record538.sh > $NR/compact_polar_cross538_output.txt
set -u
cd "$(dirname "$0")/.." || exit 1
sec() { printf '\n==== %s ====\n' "$1"; }
rc() { cat "done/$1.rc" 2>/dev/null || echo "none"; }
chk() { cut -c1-230 "$@" | grep -E "^(PASS|FAIL|[0-9]+ of [0-9]+|polish from|  class|planted restart|s = |w at |real:)"; }
box() { for m in "" _m_misplant _m_reverse _m_principal; do [ -f "logs/$1$m.log" ] || continue; echo "-- $1$m rc $(rc $1$m)"; grep -E "RESULT|PLANTED" "logs/$1$m.log" | sed -E 's/^(RESULT|PLANTED) [^ ]+ /\1 /' | cut -c1-260; done; }
sec "star identity S0 (logs/star_S0.log, rc $(rc star_S0)) and its star_label mutation (rc $(rc star_S0_m_star_label))"; chk logs/star_S0.log logs/star_S0_m_star_label.log
sec "planted restart without the scan, pos and neg (rc $(rc plantn_pos) / $(rc plantn_neg)) and its mutations (rc $(rc plantn_pos_m_start_other) $(rc plantn_pos_m_plant_sign) $(rc plantn_pos_m_box_off))"
chk logs/plantn_pos.log logs/plantn_neg.log logs/plantn_pos_m_start_other.log logs/plantn_pos_m_plant_sign.log logs/plantn_pos_m_box_off.log
sec "development box at 1.0119, Re s in [-2.0e-6, 2.6e-6] (no zero known), plain, misplant, reverse and the principal-branch run"; box strad_dev_a1.0119
sec "stradcheck of the development box (logs/stradcheck538_dev.log) and its mutations (dev/stradcheck_dev_m_*.log)"
cut -c1-250 logs/stradcheck538_dev.log; for m in wrong_w need2 principal_log exp_off; do echo "-- mutation $m"; grep -E "^FAIL|checks pass" dev/stradcheck_dev_m_$m.log | cut -c1-170; done
sec "known-root boxes K1 (1.01265, root +1.3569e-4, right of the cut) and K2 (1.0125, root -5.9659e-5, left of the cut), Re s in [-1.5e-4, 2.6e-4]"; box strad_K1_a1.01265; box strad_K2_a1.0125
sec "stradcheck of K1, K2 (logs/stradcheck538_K.log) and mutations (dev/stradcheck_K_m_*.log)"
cut -c1-250 logs/stradcheck538_K.log; for m in wrong_w need2 exp_off; do echo "-- mutation $m"; grep -E "^FAIL|checks pass" dev/stradcheck_K_m_$m.log | cut -c1-170; done
sec "development root at 1.0125 from the stored root + (3e-5, 1e-5) (R1; logs/real_dev_a1.0125.log, rc $(rc real_dev_a1.0125)) and mutations ref_off (rc $(rc real_dev_a1.0125_m_ref_off)), variant_noop (rc $(rc real_dev_a1.0125_m_variant_noop))"
chk logs/real_dev_a1.0125.log logs/real_dev_a1.0125_m_ref_off.log logs/real_dev_a1.0125_m_variant_noop.log
sec "development root at 1.0126 from the cubic start (P4; logs/real_dev_a1.0126.log, rc $(rc real_dev_a1.0126)) and mutation start_far (rc $(rc real_dev_a1.0126_m_start_far))"
chk logs/real_dev_a1.0126.log logs/real_dev_a1.0126_m_start_far.log
sec "THE ROOT at 1.012575 from the cubic start, then the 11 variants (logs/real538.log, rc $(rc real538))"; cut -c1-230 logs/real538.log | grep -vE "^  building|alpha_c ="
sec "boxes N (|Re s| < 1e-6, Re s in [-2.0e-6, 2.6e-6]) and W (Re s in [-1.5e-4, 2.6e-4]) at 1.012575"; box strad_N_a1.012575; box strad_W_a1.012575
sec "final: sign, bracket, stradcheck of N and W (logs/final538.log, rc $(rc final538))"; cut -c1-250 logs/final538.log 2>/dev/null
sec "stradcheck of N and W: mutations (dev/stradcheck_NW_m_*.log)"; for m in wrong_w need2 exp_off; do echo "-- mutation $m"; grep -E "^FAIL|checks pass" dev/stradcheck_NW_m_$m.log | cut -c1-170; done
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
sec "graph table (graph/graph_cross538.py prints the plotted numbers; the svg is not rewritten here)"
python3 graph/graph_cross538.py --out=/dev/null | grep -v '^wrote' | cut -c1-260
