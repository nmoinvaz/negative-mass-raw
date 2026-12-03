#!/bin/bash
# alpha_0 = 1.10 follow-on: B1 + controls, regression of the 1.30 base at the new commit, grid H and extras and U1 controls
# (two workers, 1 BLAS thread), then the noise test.  Logs in RAW/logs/{background,t10,noise}; never overwritten.
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
S=$RAW/scripts
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
SNAP110=$HOME/Source/negative-mass-raw/I6-mac/stars/snap/star_a1.1000.npz
cd $HOME/Source/negative-mass-i501/phase2/nonradial
for m in none bgq bglam; do
  a=""; [ $m != none ] && a="--mutate=$m"
  log=$RAW/logs/background/s110_$m.log
  [ -e $log ] || { echo "# code $(git rev-parse --short HEAD) I501_SNAP=$SNAP110" > $log
    I501_SNAP=$SNAP110 nice -n 10 $PY indep_polar501_bgcheck.py --case=t10 $a >> $log 2>&1; echo "exit $?" >> $log; }
done
nice -n 10 $S/run_t10_job.sh R_L60_N541_37ccfaa --N 541 --L 60
export I501_SNAP=$SNAP110
cut -d'|' -f1,2 $S/jobs_h110.txt | tr '|' ' ' | xargs -P 2 -L 1 bash -c 'nice -n 10 '$S'/run_t10_job.sh "$@"' _
nice -n 10 $S/run_noise_job.sh H_L50_N451 --case t10 --N 451 --L 50 --s0 1.4415e-4+0.0528j
echo queue-done > $RAW/logs/t10/h110_done.flag
