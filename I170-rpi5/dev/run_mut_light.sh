#!/bin/bash
# dev runs of the controls of P0-P6, one process at a time, after dev7 ends
P=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/06c91290-733f-4962-89e3-f19fc402486a/scratchpad/p170
while systemctl --user is-active --quiet nm-i170-dev7.service; do sleep 10; done
cd /home/nathan/Source/negative-mass-i170
export OMP_NUM_THREADS=1
for m in bump-deriv plant-h kernel-sign kernel-exp jacobi-factor theta-half sum-rule-half bound-pi shift-D lin-asym eps-flat; do
  /home/nathan/Source/negative-mass-venv314/bin/python -I notes/warp/planar_equal_limits.py --mutate=$m > $P/devlog/dev_mut_$m.log 2>&1
  echo "exit $?" >> $P/devlog/dev_mut_$m.log
done
echo done > $P/devlog/dev_mut_light.done
