#!/bin/bash
# builds notes/black_universe/bounce_complex_output.txt from the run logs in the raw folder
R=~/out236/raw/I236-negative-mass-sprite1
O=~/w236/notes/black_universe/bounce_complex_output.txt
{
echo "# bounce_complex_output.txt: outputs of record of bounce_complex.py (#236), assembled from negative-mass-raw I236-negative-mass-sprite1/runs"
echo "# each block: the command line, its output, the exit status"
for n in planted_ap planted_fd_run1 planted_fd2 merger fd_B3_q0.03 fd_B3_q0.06 fd_B3_q0.09 fd_S_m0.6 fd_B2_q0.1 vhat_check planted_ellis follow_pair refine_S_m0.35 refine_S_m0.4 refine_S_m0.45 refine_B1_q0.775; do
  echo; echo "######## $n"; cat $R/runs/$n.log 2>/dev/null
done
echo; echo "######## ap_report (argument-principle counts against the spectral counts and #223)"
cd ~/w236/notes/black_universe && ~/venv/bin/python bounce_complex.py ap_report $R 2>&1 | grep -v "^$"; echo "exit ${PIPESTATUS[0]}"
echo; echo "######## fd_report"
~/venv/bin/python bounce_complex.py fd_report $R 2>&1; echo "exit ${PIPESTATUS[0]}"
for f in $(ls $R/runs/ap_*.log | sort); do echo; echo "######## $(basename $f .log)"; cat $f; done
for f in $(ls $R/runs/spec_*.log 2>/dev/null | sort); do echo; echo "######## $(basename $f .log)"; cat $f; done
for f in $(ls $R/runs/mut_*.log 2>/dev/null | sort); do echo; echo "######## $(basename $f .log) (mutated: the exit status must be 1)"; cat $f; done
} > $O
wc -l $O
