#!/bin/bash
# lane C: polish runs, real-window counts, M = 5 planted checks; after the mutation queue has ended
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 2400 $RAW/runrec.sh $n $PY $SC "$@"; }
wait-arriba pid 15863 > /dev/null 2>&1
R run_polish_M3_even_boostcopy polish --M 3 --kmax 4 --parity even --starts 0.05,3.9,-0.05,3.85,0.0,3.95 --out $RAW/run_polish.jsonl
R run_polish_M3_odd_evencopy polish --M 3 --parity odd --starts -1.0,3.9,-1.02,3.85,-0.98,3.95 --out $RAW/run_polish.jsonl
R run_polish_M5_even_boostcopy polish --M 5 --kmax 4 --parity even --starts 0.0,3.85,0.02,3.9,-0.02,3.8 --out $RAW/run_polish.jsonl
R run_count_M3_even_realwindow count --M 3 --kmax 4 --parity even --lo -4.1 --hi 0.25 --h 0.3 --out $RAW/run_count.jsonl
R run_count_M5_even_realwindow count --M 5 --kmax 4 --parity even --lo -4.1 --hi 0.25 --h 0.3 --out $RAW/run_count.jsonl
R run_check_M5_Q3 check --M 5 --only Q3b,Q3d --out $RAW/run_check.jsonl
R run_polish_M5_odd_evencopy polish --M 5 --parity odd --starts -1.0,3.8,-1.02,3.85,-0.98,3.75 --maxit 40 --out $RAW/run_polish.jsonl
