#!/bin/bash
# the derived numbers of notes/warp/locate_signal.md section 9, from the logs of this folder
# usage: bash I251-dh170/sys/make_output.sh > notes/warp/locate_signal_output.txt   (from the root of negative-mass-raw)
cd "$(dirname "$0")/.." || exit 2
sec() { printf '\n== %s\n' "$1"; }
sec "runs of record: multisolver $(cat run_10_commit.txt) (runs 10 to 19) and $(cut -c1-7 run_30_final_commit.txt) (run 30), exit code, started, finished (UTC)"
for r in run_10_locate_all run_11_d6_grid_report run_12_late_windows_report run_13_cost_report run_14_lib_doc \
         run_15_weak_sweep_1_100 run_16_weak_sweep_heldout_101_300 run_17_locate_portable run_18_locate_avx2 \
         run_19_cost_report_again run_30_locate_final; do
  printf '%-34s rc %s  %s  %s\n' "$r" "$(cat $r.rc)" "$(cat $r.started)" "$(cat $r.finished)"
done
sec "fingerprints (runs 10, 17 default / portable / avx2+fma)"
for r in run_10_locate_all run_17_locate_portable run_18_locate_avx2 run_30_locate_final; do
  echo "$r: $(grep -o 'fingerprint 0x[0-9a-f]*' $r.log | tr '\n' ' ')"
done
sec "test results (run 10, 17, 18, 14, 30)"
for r in run_10_locate_all run_17_locate_portable run_18_locate_avx2 run_14_lib_doc run_30_locate_final; do
  echo "$r: $(grep '^test result' $r.log | tr '\n' ' ')"
done
sec "criterion 1: D6 in f64 (run 10: the test, then the legacy control; run 11: the grids)"
grep -E "^test d6_f64_is_met|^ D6  F64" run_10_locate_all.log | sed 's/^test d6_f64_is_met \.\.\. //'
grep -E "^(default|legacy|#191|without|0\.)|^ D6" run_11_d6_grid_report.log
sec "criterion 3: noise-only and entire series (runs 10 and 12; cap-open control)"
grep -E "^(test noise_only|noise only)" run_10_locate_all.log
grep -E "^cap-open" run_10_locate_all.log
grep -E "^== |^noise only|^entire" run_12_late_windows_report.log
sec "criterion 2 and the issue's control (run 10)"
grep -E "^W3 m 100 f64 seed 14|^W3 m   100 F64|breaks:" run_10_locate_all.log
echo "-- the control noise-faint (run 30 at the final HEAD)"
grep -E "noise factor 2e-3" run_30_locate_final.log
sec "criterion 4: sweep seeds 1 to 100, both grids, signal off and on (run 15)"
python3 sys/summarize_sweep.py run_15_weak_sweep_1_100.log
sec "criterion 6: held-out seeds 101 to 300, default grid (run 16)"
python3 sys/summarize_sweep.py run_16_weak_sweep_heldout_101_300.log
sec "criterion 7: the planted suite (run 10): rows, and rows that fail #191's criteria 1 to 4"
echo "rows: $(grep -cE '^( |test planted_suite \.\.\. )[A-Z][0-9A-Za-z]* +(F64|Dd|Qd) ' run_10_locate_all.log); FAILS: $(grep -c 'FAILS' run_10_locate_all.log) (the legacy control line of D6 is one)"
grep -E "without noise|^test controls_fire" run_10_locate_all.log
sec "cost of locate, signal off and on (run 13, run 19)"
grep -E "(F64|Dd|Qd): off" run_13_cost_report.log run_19_cost_report_again.log | sed 's/test locate_cost_report \.\.\. //'
sec "A3: the held-out sweep of #252 (i252_heldout/), signal on and off, against #252's own logs"
if [ -f i252_heldout/a3.finished ]; then python3 sys/compare_a3.py i252_heldout ../I252-negative-mass-sprite1; else echo "not finished"; fi
sec "diagnostic of criterion 8 (diag_qd/): per cell delta-hat over delta of the Qd lane, default grid then #191's grid"
grep -E "^W[0-9] Qd m" diag_qd/diag_qd.log | grep -v "resolved 0 " | cut -c1-260
echo "-- grid of #191"
grep -E "^W[0-9] Qd m" diag_qd/diag_qd_191.log | grep -v "resolved 0 " | cut -c1-260
echo "-- equation-error refit of the same cell, 30 seeds, grid of #191"
grep -E "^(test dbg|W[0-9] Qd m)" diag_qd/diag_wls_191.log | grep -v ": 0 ratio" | cut -c1-330
sec "the one confidently wrong result with the signal on: W3 quad-double m = 1e3 seed 83 (diag_qd/diag_seed83.log)"
cut -c1-330 diag_qd/diag_seed83.log
