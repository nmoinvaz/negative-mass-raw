#!/bin/bash
# development runs of the noise test on the planted mini BS (L = 50, N = 441 as in the planted protocol), then the mutation
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
$RAW/scripts/run_noise_job.sh mini_L50_N441 --case mini --N 441 --L 50
$RAW/scripts/run_noise_job.sh mini_L50_N441_epsscale --case mini --N 441 --L 50 --mutate epsscale
echo queue-done > $RAW/logs/noise/dev_done.flag
