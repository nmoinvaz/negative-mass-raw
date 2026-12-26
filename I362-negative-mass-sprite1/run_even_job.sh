#!/bin/bash
# usage: run_even_job.sh M KMAX R1 RTOL  (one grid point of the even-sector real-axis scan, a run of record)
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
nice -n 10 timeout 1500 $RAW/runrec.sh run_even_M$1_k$2_r$3_t$4 $HOME/venv/bin/python notes/wormhole_next/mu_inf_sectors.py even --M $1 --kmax $2 --parity even --lo -3.963 --hi 0.2 --step 0.1 --r1 $3 --rtol $4 --out $RAW/run_even.jsonl
