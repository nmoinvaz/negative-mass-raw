#!/bin/bash
# controls of the drivers and of the comparator, on the adapter binaries; logs crate_<label>_<name>.log
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
L=$HOME/out358/raw/I358-negative-mass-sprite1
P=$HOME/w358/phase2
PY=$HOME/venv/bin/python
cp $HOME/out358/bin/taylor_polar_adapter $P/nonradial/taylor_polar/target/release/taylor_polar
cp $HOME/out358/bin/taylor_radial_adapter $P/radial/taylor_radial/target/release/taylor_radial
mkdir -p $L/raw_ctl
one() { local label=$1 name=$2 dir=$3; shift 3
  local t0=$(date +%s)
  ( cd $dir && timeout 900 nice -n 10 "$@" ) > $L/crate_${label}_$name.log 2>&1
  echo "exit $? $(( $(date +%s) - t0 )) s" >> $L/crate_${label}_$name.log; }
one ctljsign polar_T1 $P/nonradial $PY taylor_polar.py --only=T1 --mutate=jsign --raw=$L/raw_ctl
one ctlplant radial_P2 $P/radial $PY taylor_radial.py --only=P2 --p-lanes=f64 --mutate=plant_sign --raw=$L/raw_ctl
for c in T1 T2 A2 T3; do SER_PLAIN=1 one serplain polar_$c $P/nonradial $PY taylor_polar.py --only=$c   --raw=$L/raw_ctl; done
for c in P1 G1 G2; do SER_PLAIN=1 one serplain radial_$c $P/radial $PY taylor_radial.py --only=$c   --raw=$L/raw_ctl; done
echo finished > $L/controls_done
