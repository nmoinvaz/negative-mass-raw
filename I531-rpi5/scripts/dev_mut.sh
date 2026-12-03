#!/bin/bash
# development: effect of each --mutate on the equilibrated solve at (L, N) = (50, 441), l = 3, mini star,
# against the raw zero of #528 D1 (-1.097318673297e-07 + 0.1332645117651i), bar 1e-8.
R=$HOME/Source/negative-mass-raw/I531-rpi5
for m in ell qsign omega kappa moncrief lead eqcol eqrow; do
  $R/scripts/run_job.sh $R/logs/dev dev_E1_mut_$m indep_polar501_ell3.py --case mini --ell 3 --N 441 --L 50 --starts 0.1335j --equil \
    --ref -1.097318673297e-07,0.1332645117651 --bar 1e-8 --mutate $m --tag dev_E1_$m
done
