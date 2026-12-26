#!/bin/bash
# lane G: mutation effects on Q5 and Q6 (M = 3), after the M = 5 cheap checks of record
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 1500 $RAW/runrec.sh $n $PY $SC "$@"; }
wait-arriba file $RAW/run_check_M5_cheap.rc > /dev/null 2>&1
R dev_mut_mu_sign_M3_Q6 check --M 3 --only Q6 --mutate=mu_sign --out $RAW/dev_check.jsonl
R dev_mut_cnt_coarse_M3_Q5 check --M 3 --only Q5 --hi 1.0 --hf 1.0 --mutate=cnt_coarse --out $RAW/dev_check.jsonl
