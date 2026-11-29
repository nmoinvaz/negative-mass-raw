#!/bin/bash
# Development pass: each mutation once, one process at a time, log and .rc per mutation.
cd /home/nathan/Source/negative-mass-i483/notes/warp || exit 1
OUT=/home/nathan/Source/negative-mass-raw/I483-rpi5/dev
for m in n4-fill pt-shift ser-a2 jets-urr; do
  nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python conical_closure_ind_k13_rank.py --mutate=$m > $OUT/m2_$m.log 2>&1
  echo $? > $OUT/m2_$m.rc
done
echo done > $OUT/m2_ALL.rc
