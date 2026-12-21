#!/bin/bash
cd /home/nathan/Source/negative-mass-i116/phase2/nonradial
R=/home/nathan/Source/negative-mass-raw
for m in reverse wrongdouble misplant onesided jsign star_eps rs_shift kmin_shift strip_off conj_s; do
  nice -n 10 env OMP_NUM_THREADS=1 /home/nathan/Source/negative-mass-venv314/bin/python -u near_axis_i116.py --raw=$R --sub=dev --bin=$PWD/taylor_polar/target/i116/release/taylor_polar --features=complex --boxes=mini_a,mini_z4,mini_z5 --mutate=$m
  echo "EXIT $m $?"
done
echo ALLDONE
