#!/bin/bash
# Stage 1: planted checks, in three lanes (a, b, c) so that at most three processes run. Usage: stage1_planted.sh a|b|c,
# then stage1_gate.sh once all three lanes have written logs/stage1/LANE_<x>. Expected status 1 means a mutation that must
# fire. The gate (stage1_gate.sh) is PASS only if every line below ended with its expected status.
. "$(dirname "$0")/lib.sh"
lane=$1
S1=logs/stage1; M=$HERE/data/stage1; Z=$HERE/data/zeros
LS=$HERE/data/stage1/lscan; RS=$HERE/data/stage1/rscan
mkdir -p $M $Z $LS $RS $HERE/$S1
S0M=-5.35e-5+0.11952j
mzero() { # tag want L robin [extra...]: a zero of the mini star on the L-scan
  local tag=$1 want=$2 L=$3 t=$4; shift 4
  local N=$((9*L)); [ $((N%2)) = 0 ] && N=$((N+1))
  run $S1/lscan $tag $want $OWN zero --bg $M/mini_R60.npz --const mini --N $N --L $L --s0 $S0M --robin $t "$@"
}
rsweep() { # R tag tail [tmut]: star at outer radius R with the tail, zero of the mini mode at L = 50 with the same tail
  local R=$1 tag=$2 t=$3 m=$4
  local mm=; [ -n "$m" ] && mm="--tmut $m"
  run $S1/rscan build_R${R}_$tag 0 $OWN build-mini --R $R --tail $t $mm --out-dir $RS --name mini_R${R}_$tag
  run $S1/rscan zero_${tag}_R$R 0 $OWN zero --bg $RS/mini_R${R}_$tag.npz --const mini --N 451 --L 50 --s0 $S0M \
      --robin $t --ext $t $mm --json $RS/${tag}_R$R.json
}
case $lane in
a)
  # tail form (C1, C1b), Riccati integration (C2), star ODE (C3), Jacobian (C4), default path (B2), planted star (C5)
  for c in sym ricc ode jac default starbc; do run $S1 chk_$c 0 $TAIL $c; done
  for m in sym_eq msign nok; do run $S1 sym_$m 1 $TAIL sym --mutate $m; done
  for m in ric_f msign nok; do run $S1 ricc_$m 1 $TAIL ricc --mutate $m; done
  run $S1 ode_ode_om 1 $TAIL ode --mutate ode_om
  run $S1 jac_jac_dm 1 $TAIL jac --mutate jac_dm
  run $S1 default_default_true1 1 $TAIL default --mutate default_true1
  for m in msign nok; do run $S1 starbc_$m 1 $TAIL starbc --mutate $m; done
  # B1: #501's default path through its own command line against its logs, after the option edits
  run $S1 b1_130 0 $OWN b1 --N 541 --L 60 --ref $R501/G_L60_N541.log --id B1_130
  run $S1 b1_130_L50 0 $OWN b1 --N 451 --L 50 --ref $R501/G_L50_N451.log --id B1_130b
  run $S1 b1_110 0 $OWN b1 --N 451 --L 50 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L50_N451.log --id B1_110
  run $S1 b1_110_L60 0 $OWN b1 --N 541 --L 60 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L60_N541.log --id B1_110b
  run $S1 b1_110_snap2 1 $OWN b1 --N 451 --L 50 --snap $SNAPD/star_a1.1000.npz --s0 1.4415e-4+0.0528j --ref $R501/H_L50_N451.log --id B1_110 --mutate snap2
  run $S1 b1_130_snap2 1 $OWN b1 --N 541 --L 60 --ref $R501/G_L60_N541.log --id B1_130 --mutate snap2
  # B3 (mini): the default mini star and its zero rebuilt bit for bit against #533's
  run $S1 build_mini_R60 0 $OWN build-mini --R 60 --out-dir $M --name mini_R60
  for f in mini_R60 mini_R60_raw16000; do
    run $S1 same_$f 0 $TAIL same --a $M/$f.npz --b $RAWD/I533-rpi5/data/stage1/$f.npz --id B3_$f
    run $S1 same_${f}_ulp 1 $TAIL same --a $M/$f.npz --b $RAWD/I533-rpi5/data/stage1/$f.npz --id B3_$f --mutate same_ulp
  done
  run $S1 zero_mini_R60 0 $OWN zero --bg $M/mini_R60.npz --const mini --N 441 --L 50 --s0 $S0M --json $Z/mini_R60.json
  run $S1 same_zero_mini_R60 0 $TAIL same --a $Z/mini_R60.json --b $RAWD/I533-rpi5/data/zeros/mini_R60.json --id B3_zero
  run $S1 same_zero_mini_R60_ulp 1 $TAIL same --a $Z/mini_R60.json --b $RAWD/I533-rpi5/data/zeros/mini_R60.json --id B3_zero --mutate same_ulp
  # C6 data: the mini zero against the polar outer radius L, star R = 60 (the star's tail is not reached below L = R)
  for L in 20 25 30 35 40 45 50; do
    for t in yukawa true1 true2; do mzero ${t}_L$L 0 $L $t --json $LS/${t}_L$L.json; done
    for m in msign nok; do mzero true1${m}_L$L 0 $L true1 --tmut $m --json $LS/true1${m}_L$L.json; done
  done
  ;;
b)
  # C7 data, the three tails
  for R in 30 35 40 45 50 55 60; do for t in yukawa true1 true2; do rsweep $R $t $t; done; done
  ;;
c)
  # C7 data, the two wrong tail forms on the star and the polar condition
  for R in 30 35 40 45 50 55 60; do for m in msign nok; do rsweep $R true1$m true1 $m; done; done
  ;;
esac
echo done > $HERE/$S1/LANE_$lane
