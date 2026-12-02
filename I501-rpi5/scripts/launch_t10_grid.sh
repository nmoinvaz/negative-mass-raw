#!/bin/bash
# two workers over jobs_t10_grid.txt, one BLAS thread each (rpi5 load rule); each job writes RAW/logs/t10/<tag>.log
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
cut -d'|' -f1,2 $RAW/scripts/jobs_t10_grid.txt | tr '|' ' ' | \
  xargs -P 2 -L 1 bash -c 'nice -n 10 '$RAW'/scripts/run_t10_job.sh "$@"' _
echo grid-done > $RAW/logs/t10/grid_done.flag
