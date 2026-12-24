#!/bin/bash
# runs of record of #293. Each step: stdout and stderr in run_NN_name.log, exit status in run_NN_name.rc. From phase2/nonradial of the worktree.
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
O=$HOME/out293/raw/I293-negative-mass-sprite2; R=$HOME/raw293/r; PY=$HOME/venv/bin/python
step() { n=$1; shift; "$@" > $O/run_$n.log 2>&1; echo $? > $O/run_$n.rc; }
lane=$1
if [ "$lane" = A ]; then
  step 01_record nice -n 10 $PY recount_i293.py --raw=$R --out-dir=$O
  step 02_flat nice -n 10 $PY recount_i293.py --raw=$R --out-dir=$O --flat
  for m in reverse wrongdouble misplant onesided rz_scale flat_zlshift flat_reverse; do
    step 03_ctl_$m nice -n 10 $PY recount_i293.py --raw=$R --out-dir=$O --mutate=$m
  done
else
  for m in zlshift zksign znonorm zrz_near zstart_sign mext0 star_eps; do
    step 04_ctl_$m nice -n 10 $PY recount_i293.py --raw=$R --out-dir=$O --mutate=$m
  done
fi
