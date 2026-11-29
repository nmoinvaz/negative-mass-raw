#!/bin/zsh
# dev_planted.sh MUT: development tree dev/m_MUT for a mutation of the planted checks (planted solutions linked from planted/; the three planted edges regenerated
# under the mutation when it acts in the edge procedure), then `analyze` under the mutation; writes dev/m_MUT/logs/analyze.txt and its exit code.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i395/notes/wormhole_evolution/settled_mass_prompt_edge.py
HERE=${0:A:h}
M=$1; T=$HERE/dev/m_$M
mkdir -p $T/planted $T/logs
for d in schwL4_h0.01 schwL4_h0.005 roberts_h0.01 roberts_h0.005 schwL1_h0.01; do
  [[ -e $T/planted/$d ]] || ln -s $HERE/planted/$d $T/planted/$d
done
case $M in
  walk_up|drop_ref_p|e_sign|em_off|em_rev)
    for k in at det nonmono; do
      nice -n 10 $PY $DRV planted_edge --kind=$k --h=0.02 --out=$T/planted/edge_${k}_h0.02 --mutate=$M > $T/logs/planted_edge_$k.txt 2>&1
      echo "planted_edge $k exit $?" >> $T/logs/exit.txt
    done;;
  *)
    for k in at det nonmono; do [[ -e $T/planted/edge_${k}_h0.02 ]] || ln -s $HERE/planted/edge_${k}_h0.02 $T/planted/edge_${k}_h0.02; done;;
esac
nice -n 10 $PY $DRV analyze --raw=$T --mutate=$M > $T/logs/analyze.txt 2>&1
echo "analyze exit $?" >> $T/logs/exit.txt
echo DONE >> $T/logs/exit.txt
