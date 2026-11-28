#!/bin/bash
# dev run 3: the checks that changed since dev run 2 (case_i, case_ii_x, cross) and the five controls that are new or were silent
RAW=$HOME/Source/negative-mass-raw/I182-rpi5
cd $HOME/Source/negative-mass-i182 || exit 2
PY=$HOME/Source/negative-mass-venv314/bin/python
mkdir -p $RAW/dev/dev3_ctl
for m in "" c-case1-weight c-x-part c-x-part-scale c-case1-drop c-cross-s; do
  n=${m:-baseline}
  /usr/bin/time -v -o $RAW/dev/dev3_ctl/$n.time nice -n 10 $PY notes/warp/sum_products_c.py --only=case_i,case_ii_x,cross ${m:+--mutate=$m} > $RAW/dev/dev3_ctl/$n.log 2>&1
  echo $? > $RAW/dev/dev3_ctl/$n.rc
done
echo done > $RAW/dev/dev3.done
