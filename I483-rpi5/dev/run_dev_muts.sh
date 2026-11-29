#!/bin/bash
# Development pass: each mutation once, one process at a time, log and .rc per mutation.
cd /home/nathan/Source/negative-mass-i483/notes/warp || exit 1
OUT=/home/nathan/Source/negative-mass-raw/I483-rpi5/dev
for m in plant-wrong det-bug dup-row dup-row-pt dup-row-sym n4-fill n2-zero n2-lin pt-shift c-jets ser-a2 jets-urr dup-expect deps-ref; do
  nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python conical_closure_ind_k13_rank.py --mutate=$m > $OUT/m_$m.log 2>&1
  echo $? > $OUT/m_$m.rc
done
echo done > $OUT/m_ALL.rc
