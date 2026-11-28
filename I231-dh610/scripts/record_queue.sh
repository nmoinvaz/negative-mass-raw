#!/bin/bash
# the runs of record (README part 2): one unit per run, at most 4 at a time, the longest first.
L=$HOME/Source/negative-mass-raw/I231-dh610/scripts/launch.sh
J="@PY@ ct_convergence.py job"
$L normal-m6 runs/job_normal_m6 7200 $J --kind=normal --ms=6 --out=@RAW@/runs
$L normal-m5 runs/job_normal_m5 7200 $J --kind=normal --ms=5 --out=@RAW@/runs
$L ghost-m5 runs/job_ghost_m5 7200 $J --kind=ghost --ms=5 --out=@RAW@/runs
$L static-m4 runs/job_static_m4 7200 $J --kind=static --ms=4 --out=@RAW@/runs
$L normal-m4 runs/job_normal_m4 7200 $J --kind=normal --ms=4 --out=@RAW@/runs
$L ghost-m4 runs/job_ghost_m4 7200 $J --kind=ghost --ms=4 --out=@RAW@/runs
$L normal-m0123 runs/job_normal_m0123 7200 $J --kind=normal --ms=0,1,2,3 --out=@RAW@/runs
$L ghost-m0123 runs/job_ghost_m0123 7200 $J --kind=ghost --ms=0,1,2,3 --out=@RAW@/runs
$L static-m0123 runs/job_static_m0123 7200 $J --kind=static --ms=0,1,2,3 --out=@RAW@/runs
