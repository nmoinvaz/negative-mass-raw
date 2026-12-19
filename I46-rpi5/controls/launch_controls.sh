#!/bin/bash
# Controls K1-K5 of record (#46), from commit 163a0b2 of wip/i46-outcome-map. Three chains, one process each, nice 10.
# <name>.log holds the control's output, <name>.rc its exit status (0 for a plain run; a mutated run must exit non-zero).
HERE=$(cd "$(dirname "$0")" && pwd)
A=$HOME/Source/negative-mass-i46/notes/ghost_admixture
P=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export NUMBA_CACHE_DIR=/tmp/claude-1000/s/245207822336/scratchpad/nbcache_i46
cd "$A" || exit 2
run() {  # name args...
  n=$1; shift
  nice -n 10 $P -I check_omap.py "$@" > "$HERE/$n.log" 2>&1; echo $? > "$HERE/$n.rc"
}
( run k4 k4
  for m in cls_sign cls_status2 cls_filler; do run k4_$m k4 --mutate=$m; done
  run k1_dx2e-3 k1 --dx=2e-3 --outdir=$HERE/k1_dx2e-3
  run k1_dx2e-3_ghostsign_ham k1 --dx=2e-3 --mutate=ghostsign_ham --outdir=$HERE/k1_dx2e-3
  run k5 k5 --dx=2e-3
  run k5_ghostsign_ham k5 --dx=2e-3 --mutate=ghostsign_ham
  run k3 k3 --dx=2e-4
  for m in ham_coeff lapse_coeff; do run k3_$m k3 --dx=2e-4 --mutate=$m; done ) &
( run k1_dx2e-4 k1 --dx=2e-4 --outdir=$HERE/k1_dx2e-4
  run k1_dx2e-4_ghostsign_ham k1 --dx=2e-4 --mutate=ghostsign_ham --outdir=$HERE/k1_dx2e-4 ) &
( run k2_dx2e-4 k2 --dx=2e-4 --outdir=$HERE/k2_dx2e-4
  run k2_dx2e-4_ghostsign_ham k2 --dx=2e-4 --mutate=ghostsign_ham --outdir=$HERE/k2_dx2e-4
  run k2_dx1e-4 k2 --dx=1e-4 --outdir=$HERE/k2_dx1e-4 ) &
wait
