#!/bin/bash
# Stage 2, after all three lanes: F1 (the flat and nolog exterior mutations still move the 1.10 zero) and the T1 diagnostics.
# F1 is met when each mutation's line FAILS the bar (exit 1: the zero moved by more than 1e-8); the baseline against itself
# must pass (exit 0), so the line can pass.
. "$(dirname "$0")/lib.sh"
S2=logs/stage2; Z=$HERE/data/zeros
for x in a b c; do [ -e $HERE/$S2/LANE_$x ] || { echo "lane $x is not done"; exit 2; }; done
c() { local tag=$1 want=$2; shift 2; run $S2 $tag $want $OWN cmp "$@"; }
c F1_flat 1 --mode le --a $Z/z110_st_tt_flat.json --b $Z/z110_st_tt.json --bar 1e-8 --id F1_flat
c F1_nolog 1 --mode le --a $Z/z110_st_tt_nolog.json --b $Z/z110_st_tt.json --bar 1e-8 --id F1_nolog
c F1_self 0 --mode le --a $Z/z110_st_tt.json --b $Z/z110_st_tt.json --bar 1e-8 --id F1_self
# the same two shifts against the old tail's baseline (#533's 1.456e-7 and 1.397e-7), for the record
c D_F1_flat_old 0 --mode diag --a $Z/z110_st_yy_flat.json --b $Z/z110_st_yy.json --id D_F1_flat_old
c D_F1_nolog_old 0 --mode diag --a $Z/z110_st_yy_nolog.json --b $Z/z110_st_yy.json --id D_F1_nolog_old
# T1: the stored-radius star against the snapshot-radius star, true tail on both, and the true-tail shift on the stored star
c T1_110 0 --mode diag --a $Z/z110_st_tt.json --b $Z/z110_L50_N451_tt.json --id T1_110
c T1_110_old 0 --mode diag --a $Z/z110_st_yy.json --b $Z/z110_L50_N451_yy.json --id T1_110_old
c T1_110_shift 0 --mode diag --a $Z/z110_st_tt.json --b $Z/z110_st_yy.json --id T1_110_shift
c T1_130 0 --mode diag --a $Z/z130_st_tt.json --b $Z/z130_L60_N541_tt.json --id T1_130
echo "stage2 done" >> $HERE/logs/exits.txt
