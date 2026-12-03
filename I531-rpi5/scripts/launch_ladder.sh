#!/bin/bash
# usage: launch_ladder.sh   the D-ladder of the README: equilibrated Newton from 0.1335j at L = 62, 64, 66, 68 (N = 9L + 1), 3 at a time.
R=$HOME/Source/negative-mass-raw/I531-rpi5
for L in 68 66 64 62; do
  N=$((9 * L + 1))
  echo "$R/scripts/run_job.sh $R/logs/real D_3a_L${L}_N${N} indep_polar501_ell3.py --case mini --ell 3 --N $N --L $L --starts 0.1335j --equil --ref -1.062289865e-07,0.133217383804 --bar 1e-6 --expect hit --tag D_3a_L${L}_N${N}"
done | xargs -P 3 -I{} bash -c "{}"
