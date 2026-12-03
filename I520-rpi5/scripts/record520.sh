#!/bin/bash
# #520: collates the output of record from the files of this folder (no number is typed here).
# Run from the raw folder: bash scripts/record520.sh > $NR/compact_polar_branch520_output.txt
set -u
cd "$(dirname "$0")/.." || exit 1
sec() { printf '\n==== %s ====\n' "$1"; }
sec "planted continuation P12 (runs/plant12_report.txt)";                       cat runs/plant12_report.txt
sec "NPA, NPB (runs/nparith.txt, runs/npb_B.txt); arm A grid-edge result is in runs/nprepeat_A.json"; cat runs/nparith.txt runs/npb_B.txt
sec "reroot of the frozen track, projected reading, noproj control, read_shift mutation (runs/reroot_*.json)"
python3 - <<'PY'
import json
for f in ("reroot_proj", "reroot_noproj", "reroot_noproj_read_shift"):
    d = json.load(open(f"runs/{f}.json")); r = d["rows"]
    print(f"{f}: proj {d['proj']} mutate {d['mutate']}; {sum(x['ok'] for x in r)} of {len(r)} ok; max |new - stored| {max(x['diff'] for x in r):.2e}")
PY
sec "frozen-D track and its report (runs/real_track_report.txt)";               cat runs/real_track_report.txt
sec "refinement track report (logs/refine_report.log, rc $(cat done/refine_report.rc))"; cat logs/refine_report.log
sec "K1, frozen track (runs/kmin_real.txt)";                                    cat runs/kmin_real.txt
sec "K1, refinement (logs/refine_kmin.log, rc $(cat done/refine_kmin.rc)) and k_sign mutation"; cat logs/refine_kmin.log logs/refine_kmin_ksign.log
sec "X1: 1.0128 and its mutations (logs/x1_1.0128*.log)";                       grep -hE "^(PASS|FAIL|[0-9]+ of)" logs/x1_1.0128.log logs/x1_1.0128_x1_shift.log logs/x1_1.0128_x1_ref.log
sec "X1 tables of the other stars, noise probe (runs/part4_tables.md, runs/noise_probe.txt)"; cat runs/part4_tables.md runs/noise_probe.txt
sec "star table (scripts/kappa_table.py --md)";                                 python3 scripts/kappa_table.py --md
sec "boxcheck p_ plain (logs/boxcheck_p.log)";                                  cut -c1-150 logs/boxcheck_p.log | grep -E "^(PASS|FAIL|[0-9]+ of|B2)"
sec "boxcheck p_ cb_off, w_off (mutations)";                                    cut -c1-150 logs/boxcheck_p_cb_off.log logs/boxcheck_p_w_off.log | grep -E "[0-9]+ of [0-9]+ box"
sec "boxcheck q_ plain (logs/boxcheck_q.log) and cb_off";                       cut -c1-150 logs/boxcheck_q.log logs/boxcheck_q_cb_off.log | grep -E "[0-9]+ of [0-9]+ box"; cut -c1-90 logs/boxcheck_q.log | grep -E "^(PASS|FAIL)"
