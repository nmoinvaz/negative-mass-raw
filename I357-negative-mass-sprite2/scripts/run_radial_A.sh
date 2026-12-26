#!/bin/bash
cd ~/w357/phase2/radial
export TR_BIN=/home/sprite/out357/tgt_radial/release/taylor_radial PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
for m in none arbstart start; do
  if [ $m = none ]; then extra=""; else extra="--mutate=$m"; fi
  nice -n 10 /home/sprite/venv/bin/python taylor_radial.py --only=A $extra --raw=/home/sprite/out357/raw/I357-negative-mass-sprite2/nonexistent > /home/sprite/out357/raw/I357-negative-mass-sprite2/crate_radial_A_$m.log 2>&1
  echo "exit=$?" >> /home/sprite/out357/raw/I357-negative-mass-sprite2/crate_radial_A_$m.log
done
