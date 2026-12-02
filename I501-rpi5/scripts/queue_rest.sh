#!/bin/bash
# stage 1 (two workers, 1 BLAS thread): T2 noise test at T10 || T1b kappa at L = 40; stage 2 (alone, 2 BLAS threads): T2c
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
S=$RAW/scripts
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
( $S/run_noise_job.sh T10_L60_N541 --case t10 --N 541 --L 60 ) &
( nice -n 10 $S/run_t10_job.sh T1b_base_L40 --N 361 --L 40; nice -n 10 $S/run_t10_job.sh T1b_kappa_L40 --N 361 --L 40 --mutate kappa ) &
wait
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
nice -n 10 $S/run_t10_job.sh T2c_t10_2thr --N 541 --L 60
I501_MINIBS=$RAW/data/minibs_own_star.npz nice -n 10 $S/run_t10_job.sh T2c_mini_2thr --case mini --N 441 --L 50
echo queue-done > $RAW/logs/t10/rest_done.flag
