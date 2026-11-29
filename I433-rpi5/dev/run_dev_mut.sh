#!/bin/bash
# development pass: each mutation once through the final script, no controls loop
D=$HOME/Source/negative-mass-raw/I433-rpi5/dev
cd $HOME/Source/negative-mass-i433/notes/warp
for m in a10-typo a10-lead a12-tail a12-sign a12-drop odd-11 ser-a2 pair-vieta frob-rho start-coef f3-sign dir-wrong ref-k8 digit-1pct deps-expect; do
  ( time nice -n 10 $HOME/Source/negative-mass-venv314/bin/python conical_closure_ind_k13.py --mutate=$m --sercache=$D/ser13_from_I372.txt ) > $D/d12_mut_$m.log 2>&1
  echo $? > $D/d12_mut_$m.rc
done
echo done > $D/d12.done
