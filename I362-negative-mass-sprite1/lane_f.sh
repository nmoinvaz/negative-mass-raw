#!/bin/bash
# lane F: the cheap checks of record at M = 3 and 5 with the frozen code, after the diagnostic count of the odd sector at M = 5
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 1500 $RAW/runrec.sh $n $PY $SC "$@"; }
wait-arriba file $RAW/run_count_M5_odd_diag.rc > /dev/null 2>&1
R run_check_M3_cheap check --M 3 --only Q0,Q1,Q2,Q3a,Q4,Q6 --out $RAW/run_check.jsonl
R run_check_M5_cheap check --M 5 --only Q0,Q1,Q3a,Q4,Q6 --out $RAW/run_check.jsonl
