#!/bin/bash
# dev_mut_tree.sh MUT: development tree dev/m_MUT for a mutation that acts where the records are made. ps_next: `edge` and `gain --center=ps` at B = 0.158 and 0.159 (h = 0.02) run under the
# mutation, then `analyze` (unmutated) of that tree. walk_up, drop_ref_p, em_rev, em_off, e_sign: the three planted edges regenerated under the mutation, then `analyze --noreal` under it.
# Logs dev/m_MUT/logs/*.txt, never overwritten (a log that exists is a skip).
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/negative-mass-venv314/bin/python
X=~/Source/negative-mass-i397/notes/wormhole_evolution/settled_mass_prompt_edge0025.py
M=$1; D=~/Source/negative-mass-raw/I397-dh610/dev/m_$M
mkdir -p $D/logs
job() { local nm=$1; shift; local lg=$D/logs/$nm.txt; [ -e $lg ] && { echo "$nm skipped" >> $D/logs/exit.txt; return; }; nice -n 10 "$@" > $lg 2>&1; echo "$nm exit $?" >> $D/logs/exit.txt; }
case $M in
  ps_next)
    for B in 0.158 0.159; do
      job edge_B$B $PY $X edge --raw=$D --B=$B --h=0.02 --tol=5e-11 --mutate=$M
      job gain_ps_B$B $PY $X gain --raw=$D --B=$B --h=0.02 --center=ps --mutate=$M
    done
    job analyze $PY $X analyze --raw=$D --h=0.02 --bs=0.158,0.159 --b2= --stall_end=0.159 --noplanted;;
  walk_up|drop_ref_p|em_rev|em_off|e_sign)
    for k in at det nonmono; do job planted_edge_$k $PY $X planted_edge --kind=$k --h=0.02 --out=$D/planted/edge_${k}_h0.02 --mutate=$M; done
    job analyze $PY $X analyze --raw=$D --noreal --mutate=$M;;
esac
echo "DONE" >> $D/logs/exit.txt
