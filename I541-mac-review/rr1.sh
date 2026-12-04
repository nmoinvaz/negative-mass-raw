#!/bin/bash
# RR1: #541's readers rerun on the Mac with each log's argv, /home/nathan moved to $HOME.
RV=$HOME/Source/negative-mass-raw/I541-mac-review; LG=$HOME/Source/negative-mass-raw/I541-rpi5/logs
cd $HOME/Source/negative-mass-rv541/phase2/nonradial || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for t in p2_r_prim_Ga p2_r_prim_Gb p2_r_prim_S70 p3_spread_3a; do
  L=$RV/logs/RR1_$t.log; [ -e "$L" ] && { echo "$L exists"; continue; }
  argv=$(head -1 $LG/$t.log | cut -d' ' -f4- | sed "s|/home/nathan|$HOME|g")
  $HOME/Source/negative-mass/.venv/bin/python $argv > $L 2>&1; echo "exit $?" >> $L
  if diff <(sed 1d $LG/$t.log) $L > /dev/null; then echo "RR1 $t: equal"; else echo "RR1 $t: DIFFERENT"; diff <(sed 1d $LG/$t.log) $L | head -6; fi
done
