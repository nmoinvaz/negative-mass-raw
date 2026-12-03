#!/bin/bash
# usage: launch_queue.sh <jobs file> <done flag name> : one worker over a jobs file (tag|solver args), one BLAS thread,
# logs RAW/logs/t10/<tag>.log via run_t10_job.sh (never overwritten); writes logs/t10/<flag> when the queue ends.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
cut -d'|' -f1,2 "$1" | tr '|' ' ' | xargs -P 1 -L 1 bash -c 'nice -n 10 '$RAW'/scripts/run_t10_job.sh "$@"' _
echo queue-done > $RAW/logs/t10/$2
