#!/bin/bash
S=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad
for m in port-km phi-z q-sign start-bar ser-k13 shift-C mirror-sign cmp-F-only prec-low; do
  nice -n 10 env OMP_NUM_THREADS=1 ~/Source/negative-mass-venv314/bin/python ~/Source/negative-mass-i417/notes/warp/conical_params_starts.py --mutate=$m --sample --no-controls > $S/ctl/$m.log 2> $S/ctl/$m.err
  echo $? > $S/ctl/$m.rc
done
echo done > $S/ctl/ALL
