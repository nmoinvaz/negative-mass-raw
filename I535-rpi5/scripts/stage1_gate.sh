#!/bin/bash
# Stage 1 gate: the scans of the planted zero files (C6, C7) and their mutations, then GATE = PASS only if every stage 1
# line, in all three lanes, ended with its expected status. Stage 2 does not start unless GATE says PASS.
. "$(dirname "$0")/lib.sh"
S1=logs/stage1; LS=$HERE/data/stage1/lscan; RS=$HERE/data/stage1/rscan
for x in a b c; do [ -e $HERE/$S1/LANE_$x ] || { echo "lane $x is not done"; exit 2; }; done
[ -e $HERE/$S1/GATE ] && { echo "GATE exists"; exit 2; }
XL=20,25,30,35,40,45,50; XR=30,35,40,45,50,55,60
# C6: the true tails against the old one, and the three mutations (s6 moved, wrong sign of M, M term without 1/k)
run $S1 scan_C6 0 $TAIL scan --dir $LS --tags yukawa,true1,true2 --x $XL --var L --id C6 --floor 1e-8 --factor 30
run $S1 scan_C6_flip 1 $TAIL scan --dir $LS --tags yukawa,true1,true2 --x $XL --var L --id C6 --floor 1e-8 --factor 30 --mutate scan_flip
run $S1 scan_C6_msign 1 $TAIL scan --dir $LS --tags yukawa,true1msign --x $XL --var L --id C6 --floor 1e-8 --factor 30
run $S1 scan_C6_nok 1 $TAIL scan --dir $LS --tags yukawa,true1nok --x $XL --var L --id C6 --floor 1e-8 --factor 30
# C7: the star's outer radius (ratio mode), same mutations
run $S1 scan_C7 0 $TAIL scan --dir $RS --tags yukawa,true1,true2 --x $XR --var R --id C7 --mode ratio --ratio 0.15 --res 1e-7 --floor 1e-8 --factor 10
run $S1 scan_C7_flip 1 $TAIL scan --dir $RS --tags yukawa,true1,true2 --x $XR --var R --id C7 --mode ratio --ratio 0.15 --res 1e-7 --floor 1e-8 --factor 10 --mutate scan_flip
run $S1 scan_C7_msign 1 $TAIL scan --dir $RS --tags yukawa,true1msign --x $XR --var R --id C7 --mode ratio --ratio 0.15 --res 1e-7 --floor 1e-8 --factor 10
run $S1 scan_C7_nok 1 $TAIL scan --dir $RS --tags yukawa,true1nok --x $XR --var R --id C7 --mode ratio --ratio 0.15 --res 1e-7 --floor 1e-8 --factor 10
bad=$(awk '$1 ~ /^logs\/stage1\// && $3 != $5' $HERE/logs/exits.txt | wc -l)
n=$(awk '$1 ~ /^logs\/stage1\//' $HERE/logs/exits.txt | wc -l)
if [ "$bad" = 0 ]; then echo PASS > $HERE/$S1/GATE; else echo FAIL > $HERE/$S1/GATE; fi
echo "stage1 done gate=$(cat $HERE/$S1/GATE) lines=$n unexpected=$bad" >> $HERE/logs/exits.txt
