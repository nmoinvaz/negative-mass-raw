#!/bin/bash
# lane H: the odd sector's real zero near -1 seen in the even coordinate (mu + i w), M = 3 and 5
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
SC=notes/wormhole_next/mu_inf_sectors.py; PY=$HOME/venv/bin/python
R() { n=$1; shift; nice -n 10 timeout 1500 $RAW/runrec.sh $n $PY $SC "$@"; }
R run_polish_M3_even_oddzerocopy polish --M 3 --kmax 4 --parity even --starts -0.95,3.9,-0.98,3.85,-0.93,3.95 --out $RAW/run_polish.jsonl
R run_polish_M5_even_oddzerocopy polish --M 5 --kmax 4 --parity even --starts -1.0,3.85,-1.02,3.8,-0.98,3.9 --out $RAW/run_polish.jsonl
