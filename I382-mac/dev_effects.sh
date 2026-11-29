#!/bin/zsh
# Development runs of #382: dev_effects.sh TREE MUTATION|none [fam|nofam]
# Builds a development tree (not records): planted solutions (as #381), the planted families through scan and bisection (h = 0.02), and the real member's
# delta = 1e-8 points at B = 0.2 (h = 0.01 and 0.005, X = 30; R1 against #381, HA1) and B = 0.1 (h = 0.01; the stall-side checks' development instance, not a scan B).
# Output goes to ./dev/<TREE> beside this script; the code checkout is ~/Source/negative-mass-i382.
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
DRV=~/Source/negative-mass-i382/notes/wormhole_evolution/settled_mass_prompt_fate.py
HERE=${0:A:h}
R=$HERE/dev/$1; M=$2; FAM=${3:-fam}
mm=(); [[ $M != none ]] && mm=(--mutate=$M)
run() { nice -n 10 $PY $DRV "$@"; }
mkdir -p $R/planted $R/logs
if [[ $FAM != famonly ]]; then
  for h in 0.01 0.005; do
    run planted --kind=schw --L=4 --h=$h --out=$R/planted/schwL4_h$h $mm > $R/logs/planted_schwL4_h$h.txt 2>&1
    run planted --kind=roberts --h=$h --out=$R/planted/roberts_h$h $mm > $R/logs/planted_roberts_h$h.txt 2>&1
  done
  run planted --kind=schw --L=1 --h=0.01 --out=$R/planted/schwL1_h0.01 $mm > $R/logs/planted_schwL1.txt 2>&1
  run lane --raw=$R --B=0.2 --h=0.01 --kinds=ref $mm > $R/logs/lane_B0.2_h0.01.txt 2>&1
  run lane --raw=$R --B=0.2 --h=0.005 --kinds=ref $mm > $R/logs/lane_B0.2_h0.005.txt 2>&1
  run lane --raw=$R --B=0.1 --h=0.01 --kinds=ref $mm > $R/logs/lane_B0.1_h0.01.txt 2>&1
fi
if [[ $FAM != nofam ]]; then
  for k in up dn none dn_d; do
    run planted_fam --kind=$k --h=0.02 --out=$R/planted/fam_${k}_h0.02 $mm > $R/logs/planted_fam_$k.txt 2>&1
  done
  run planted_fam --kind=dn --h=0.01 --out=$R/planted/fam_dn_h0.01 $mm > $R/logs/planted_fam_dn_h0.01.txt 2>&1
fi
run analyze --raw=$R --bs3=0.1 $mm > $R/logs/analyze.txt 2>&1; echo "$1 ($M): analyze exit $?"
