#!/bin/bash
# Stage 1: planted checks. Gate: every required line below must give its expected exit status, else GATE=FAIL and
# stage 2 does not start. Expected status 1 means a mutation that must fire.
. "$(dirname "$0")/lib.sh"
S1=logs/stage1; M=$HERE/data/stage1; Z=$HERE/data/zeros
gate=0
# mini star at R = 60 (the radius of #501's own mini star), P1 inside
run $S1 build_mini_R60 0 $OWN build-mini --R 60 --out-dir $M --name mini_R60 || gate=1
run $S1 build_mini_R60_nonest 1 $OWN build-mini --R 60 --out-dir $M --name mini_R60_nonest --mutate nonest || gate=1
run $S1 build_mini_R60_qeps 1 $OWN build-mini --R 60 --out-dir $M --name mini_R60_qeps --mutate qeps || gate=1
run $S1 build_mini_R60_deg3 1 $OWN build-mini --R 60 --out-dir $M --name mini_R60_deg3 --mutate deg3 || gate=1
# not gating: rich_odd is expected not to fire at the mini star
run $S1 build_mini_R60_rich_odd 0 $OWN build-mini --R 60 --out-dir $M --name mini_R60_rich_odd --mutate rich_odd
# B1: #501's default path through its own command line against its logs
run $S1 b1_130 0 $OWN b1 --N 541 --L 60 --ref $R501/G_L60_N541.log --id B1_130 || gate=1
run $S1 b1_130_L50 0 $OWN b1 --N 451 --L 50 --ref $R501/G_L50_N451.log --id B1_130b || gate=1
run $S1 b1_110 0 $OWN b1 --N 451 --L 50 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L50_N451.log --id B1_110 || gate=1
run $S1 b1_110_L60 0 $OWN b1 --N 541 --L 60 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L60_N541.log --id B1_110b || gate=1
run $S1 b1_110_snap2 1 $OWN b1 --N 451 --L 50 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L50_N451.log --id B1_110 --mutate snap2 || gate=1
run $S1 b1_130_snap2 1 $OWN b1 --N 541 --L 60 --ref $R501/G_L60_N541.log --id B1_130 --mutate snap2 || gate=1
# P2: the planted l = 2 mode of the mini star through the new reader, against #501's value from its own mini star
ref=$RAWD/I501-rpi5/logs/noise/mini_L50_N441.log
run $S1 zero_mini_R60 0 $OWN zero --bg $M/mini_R60.npz --const mini --N 441 --L 50 --s0 -5.35e-5+0.11952j --ref $ref --bar 1e-7 --id P2 --json $Z/mini_R60.json || gate=1
run $S1 zero_mini_R60_roll 1 $OWN zero --bg $M/mini_R60.npz --const mini --N 441 --L 50 --s0 -5.35e-5+0.11952j --ref $ref --bar 1e-7 --id P2 --mutate roll || gate=1
run $S1 zero_mini_R60_nonest 1 $OWN zero --bg $M/mini_R60_nonest.npz --const mini --N 441 --L 50 --s0 -5.35e-5+0.11952j --ref $ref --bar 1e-7 --id P2 || gate=1
# not gating: expected not to fire (a 1e-6 relative change of Q moves the mini zero by 1e-9)
run $S1 zero_mini_R60_qeps 0 $OWN zero --bg $M/mini_R60_qeps.npz --const mini --N 441 --L 50 --s0 -5.35e-5+0.11952j --ref $ref --bar 1e-7 --id P2
[ -e $HERE/$S1/GATE ] && { echo "GATE exists"; exit 2; }
if [ $gate = 0 ]; then echo PASS > $HERE/$S1/GATE; else echo FAIL > $HERE/$S1/GATE; fi
echo "stage1 done gate=$(cat $HERE/$S1/GATE)" >> $HERE/logs/exits.txt
