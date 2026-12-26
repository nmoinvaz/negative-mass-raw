#!/bin/bash
# usage: run_count_job.sh NAME M PARITY KMAX|- LO HI [extra args]   (an argument-principle count of record)
export CLD_CLONE=~/cld360 RAW34=~/raw362/r/I34-mac OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
n=$1; M=$2; P=$3; K=$4; LO=$5; HI=$6; shift 6
KA=""; [ "$K" != "-" ] && KA="--kmax $K"
nice -n 10 timeout 2400 $RAW/runrec.sh $n $HOME/venv/bin/python notes/wormhole_next/mu_inf_sectors.py count --M $M --mode test --parity $P $KA --lo $LO --hi $HI --out $RAW/run_count.jsonl "$@"
