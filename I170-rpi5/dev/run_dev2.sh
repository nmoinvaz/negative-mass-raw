#!/bin/bash
# dev round 2: checks P0-P6, new light controls, P7, P7 controls; one process at a time
P=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/06c91290-733f-4962-89e3-f19fc402486a/scratchpad/p170
cd /home/nathan/Source/negative-mass-i170
export OMP_NUM_THREADS=1
PY=/home/nathan/Source/negative-mass-venv314/bin/python
run() { # name, args...
  n=$1; shift
  $PY -I notes/warp/planar_equal_limits.py "$@" > $P/devlog/dev2_$n.log 2>&1
  echo "exit $?" >> $P/devlog/dev2_$n.log
}
run checks_P0-P6 --skip=P7 --no-controls
for m in coarse-quad stencil-2nd zero-linear kappa-scale dead-lin dead-nonzero; do run mut_$m --mutate=$m; done
run P7 --only=P7 --no-controls
for m in no-correction dead-window lam-zero coarse-b chart-early; do run mut_$m --mutate=$m; done
echo done > $P/devlog/dev2.done
