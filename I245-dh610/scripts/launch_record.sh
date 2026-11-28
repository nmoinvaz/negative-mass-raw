#!/bin/bash
# the runs of record: one transient user unit, 4 parallel processes, nice 10, heaviest first (job file order)
cd "$HOME/Source/negative-mass-raw/I245-dh610" || exit 1
systemd-run --user --unit=nm-i245-rec --nice=10 --property=KillMode=control-group \
  -E NUMBA_NUM_THREADS=1 -E OMP_NUM_THREADS=1 -E NUMBA_CACHE_DIR=/tmp/nm-i245-numba \
  "$PWD/scripts/run_jobs.sh" "$PWD/scripts/jobs_record.txt" "$PWD/runs" "$PWD/runs_logs" 4
