#!/bin/bash
# lane E: the boost copy of the even sector at M = 3 for |k| = 2 and 6, after the even real-axis runs
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 1500 $RAW/runrec.sh $n $PY $SC "$@"; }
wait-arriba file $RAW/run_even_M3_k6_r0.2_t1e-12.rc > /dev/null 2>&1
R run_polish_M3_even_k2_boostcopy polish --M 3 --kmax 2 --parity even --starts 0.0,3.9,-0.05,3.85,0.05,3.95 --out $RAW/run_polish.jsonl
R run_polish_M3_even_k6_boostcopy polish --M 3 --kmax 6 --parity even --starts 0.0,3.9,-0.05,3.85,0.05,3.95 --out $RAW/run_polish.jsonl
