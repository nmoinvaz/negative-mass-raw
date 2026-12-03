#!/bin/bash
# Stage 2: the real stars. Starts only when logs/stage1/GATE says PASS. A line whose result differs from its expected
# status is recorded in logs/exits.txt and does not stop the stage (a failed check is a result). Usage: stage2_real.sh a|b|c
# (a = 1.30, b = 1.10, c = the stars at #529's mesh radius), then stage2_post.sh when all three lanes are done.
# Zero names: <setting>_yy old tail (default path, must equal #533's), _tt primary (true1 on star and polar condition),
# _ty star only, _yt polar condition only, _22 true2, _msign wrong sign of M.
. "$(dirname "$0")/lib.sh"
[ "$(cat $HERE/logs/stage1/GATE 2>/dev/null)" = PASS ] || { echo "stage 1 gate is not PASS"; exit 2; }
lane=$1
S2=logs/stage2; M=$HERE/data/real; Z=$HERE/data/zeros; Z533=$RAWD/I533-rpi5/data/zeros; R533=$RAWD/I533-rpi5/data/real
mkdir -p $M $Z $HERE/$S2
R110=$($PY -c "import numpy as np; print(repr(float(np.load('$SNAPD/star_a1.1000.npz')['R'])))")
R130=$($PY -c "import numpy as np; print(repr(float(np.load('$SNAPD/star_a1.3000.npz')['R'])))")
echo "snapshot R: 1.10 $R110, 1.30 $R130" >> $HERE/$S2/snapshot_R_$lane.txt
S0_130=9.926839e-5+0.01906807j; S0_110=1.441502e-4+0.05283095j
G60=$R501/G_L60_N541.log; G50=$R501/G_L50_N451.log; H50=$R501/H_L50_N451.log; H60=$R501/H_L60_N541.log
# build <alpha> <R> <name> [flags]: R = 0 is #529's own mesh radius
build() { local a=$1 R=$2 name=$3; shift 3
  run $S2 build_$name 0 $OWN build --alpha $a --R $R --out-dir $M --name $name "$@"; }
# zero <tag> <star> <N> <L> <s0> <robin form> [flags]
zero() { local tag=$1 bg=$2 N=$3 L=$4 s0=$5 t=$6; shift 6
  run $S2 $tag 0 $OWN zero --bg $M/$bg.npz --N $N --L $L --s0 $s0 --robin $t --json $Z/$tag.json "$@"; }
# same <tag> <a> <b> <id>: bit for bit, then the control that one ulp must break
same() { run $S2 same_$1 0 $TAIL same --a $2 --b $3 --id $4
  run $S2 same_$1_ulp 1 $TAIL same --a $2 --b $3 --id $4 --mutate same_ulp; }
# the stars of one alpha at the snapshot radius: yukawa (default, must equal #533's), true1 (primary), true2 (diagnostic),
# and A0: #501's residual check of the static-star equations on the primary star through its unchanged command line
stars() { local a=$1 R=$2 own=$3
  build $a $R ${own}_y; same ${own}_y $M/${own}_y.npz $R533/$own.npz B3r_$own
  build $a $R ${own}_t1 --tail true1
  build $a $R ${own}_t2 --tail true2
  run $S2 bgcheck_$own 0 env I501_SNAP=$M/${own}_t1.npz $PY indep_polar501_bgcheck.py --case=t10
  for m in bgq bglam; do run $S2 bgcheck_${own}_$m 1 env I501_SNAP=$M/${own}_t1.npz $PY indep_polar501_bgcheck.py --case=t10 --mutate=$m; done
}
# the zeros of one setting and the checks on them
setting() { local tag=$1 own=$2 N=$3 L=$4 s0=$5 ref=$6
  zero ${tag}_yy ${own}_y $N $L $s0 yukawa
  same ${tag}_yy $Z/${tag}_yy.json $Z533/$tag.json B3r_$tag
  zero ${tag}_tt ${own}_t1 $N $L $s0 true1 --ext true1 --positive --id A2p_$tag
  zero ${tag}_ty ${own}_t1 $N $L $s0 yukawa --ext true1
  zero ${tag}_yt ${own}_y $N $L $s0 true1 --ext true1
  zero ${tag}_22 ${own}_t2 $N $L $s0 true2 --ext true2
  zero ${tag}_msign ${own}_t1 $N $L $s0 true1 --ext true1 --tmut msign
  # A2t against #533's zero, A2s against #501's; the control for each is #533's lameps zero (1e-6 relative on Lam),
  # which must fail the same bar where #533 stored one
  run $S2 A2t_$tag 0 $OWN cmp --mode le --a $Z/${tag}_tt.json --b $Z533/$tag.json --bar 1e-6 --id A2t_$tag
  run $S2 A2s_$tag 0 $OWN cmp --mode le --a $Z/${tag}_tt.json --b $ref --bar 1e-6 --id A2s_$tag
  if [ -e $Z533/${tag}_lameps.json ]; then
    run $S2 A2t_${tag}_ctrl 1 $OWN cmp --mode le --a $Z533/${tag}_lameps.json --b $Z533/$tag.json --bar 1e-6 --id A2t_$tag
    run $S2 A2s_${tag}_ctrl 1 $OWN cmp --mode le --a $Z533/${tag}_lameps.json --b $ref --bar 1e-6 --id A2s_$tag
  fi
  # the sign of Re s: the box with Re s < 0 must fail
  run $S2 A2p_${tag}_ctrl 1 $OWN cmp --mode box --a $Z/${tag}_tt.json --box=-1,0,-1,1 --id A2p_$tag
  # A5: the wrong sign of M moves the zero further than the true tail does; identity must fail
  run $S2 A5_$tag 0 $OWN cmp --mode gt --a $Z/${tag}_msign.json --b $Z/${tag}_tt.json --c $Z/${tag}_yy.json --id A5_$tag
  run $S2 A5_${tag}_identity 1 $OWN cmp --mode gt --a $Z/${tag}_tt.json --b $Z/${tag}_tt.json --c $Z/${tag}_yy.json --id A5_$tag --mutate identity
  # diagnostics
  for p in tt:yy ty:yy yt:yy 22:tt msign:tt; do a=${p%%:*}; b=${p##*:}
    run $S2 D_${tag}_${a}_$b 0 $OWN cmp --mode diag --a $Z/${tag}_$a.json --b $Z/${tag}_$b.json --id D_${tag}_${a}_$b; done
}
case $lane in
a)
  stars 1.30 $R130 own130
  setting z130_L60_N541 own130 541 60 $S0_130 $G60
  setting z130_L50_N451 own130 451 50 $S0_130 $G50
  ;;
b)
  stars 1.10 $R110 own110
  setting z110_L50_N451 own110 451 50 $S0_110 $H50
  setting z110_L60_N541 own110 541 60 $S0_110 $H60
  ;;
c)
  # the stars at #529's mesh radius (R = 47.62 at 1.10, so the polar zero at L = 50 uses the analytic exterior; 64.18 at 1.30)
  build 1.10 0 st110_y; same st110_y $M/st110_y.npz $R533/st110.npz B3r_st110
  build 1.10 0 st110_t1 --tail true1
  build 1.30 0 st130_t1 --tail true1
  # the old tail through the stored-radius path against #533, with the two exterior mutations (L > R, so ext acts)
  zero z110_st_yy st110_y 451 50 $S0_110 yukawa;                same z110_st_yy $Z/z110_st_yy.json $Z533/z110_L50_N451_stored.json B3r_st110z
  zero z110_st_yy_flat st110_y 451 50 $S0_110 yukawa --tail flat;   same z110_st_yy_flat $Z/z110_st_yy_flat.json $Z533/z110_L50_N451_stored_flat.json B3r_st110z_flat
  zero z110_st_yy_nolog st110_y 451 50 $S0_110 yukawa --tail nolog; same z110_st_yy_nolog $Z/z110_st_yy_nolog.json $Z533/z110_L50_N451_stored_nolog.json B3r_st110z_nolog
  # F1: the true tail as baseline, then the same two exterior mutations
  zero z110_st_tt st110_t1 451 50 $S0_110 true1 --ext true1
  zero z110_st_tt_flat st110_t1 451 50 $S0_110 true1 --ext true1 --tail flat
  zero z110_st_tt_nolog st110_t1 451 50 $S0_110 true1 --ext true1 --tail nolog
  # 1.30 stored-radius star (R = 64.18 > L = 60): the star side only
  zero z130_st_tt st130_t1 541 60 $S0_130 true1 --ext true1
  ;;
esac
echo done > $HERE/$S2/LANE_$lane
