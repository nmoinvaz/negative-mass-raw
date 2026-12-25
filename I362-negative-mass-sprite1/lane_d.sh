#!/bin/bash
# lane D: mutation effects on the long checks (M = 3), after the M = 5 count of the odd sector has ended
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 1500 $RAW/runrec.sh $n $PY $SC "$@"; }
wait-arriba file $RAW/run_count_M5_odd.rc > /dev/null 2>&1
R dev_mut_nomubar_M3_Q3d check --M 3 --only Q3d --mutate=nomubar --out $RAW/dev_check.jsonl
R dev_mut_mu_sign_M3_Q3d check --M 3 --only Q3d --mutate=mu_sign --out $RAW/dev_check.jsonl
R dev_mut_cnt_half_M3_Q3b check --M 3 --only Q3b --mutate=cnt_half --out $RAW/dev_check.jsonl
