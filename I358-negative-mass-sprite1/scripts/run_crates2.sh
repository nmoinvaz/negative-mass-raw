#!/bin/bash
# usage: run_crates2.sh <label> polar|radial ; one crate, its own binary copy only
label=$1; which=$2
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
L=$HOME/out358/raw/I358-negative-mass-sprite1
P=$HOME/w358/phase2
PY=$HOME/venv/bin/python
mkdir -p $L/raw_$label
one() { local name=$1 dir=$2; shift 2
  local t0=$(date +%s)
  ( cd $dir && timeout 1500 nice -n 10 "$@" ) > $L/crate_${label}_$name.log 2>&1
  echo "exit $? $(( $(date +%s) - t0 )) s" >> $L/crate_${label}_$name.log; }
if [ $which = polar ]; then
  cp $HOME/out358/bin/taylor_polar_$label $P/nonradial/taylor_polar/target/release/taylor_polar
  for c in ${POLAR_CHECKS:-T1 T2 R1 P1 P0 P2 S1 S2 S3 T3 A2 A6 A4 A5 V1 V2 V3 L1}; do
    one polar_$c $P/nonradial $PY taylor_polar.py --only=$c --raw=$L/raw_$label
  done
  one polar_rows_QP_RA2 $P/nonradial $PY taylor_polar.py --rows --only=QP,RA2 --raw=$L/raw_$label
else
  cp $HOME/out358/bin/taylor_radial_$label $P/radial/taylor_radial/target/release/taylor_radial
  for c in ${RADIAL_CHECKS:-P1 P2 P3 G1 G2 S1 S2 S3 A PE}; do
    one radial_$c $P/radial $PY taylor_radial.py --only=$c --raw=$L/raw_$label
  done
fi
echo finished > $L/crates_${label}_${which}_done
