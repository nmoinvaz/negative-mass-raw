#!/bin/bash
cd /home/nathan/Source/negative-mass-i335/notes/black_universe
export OMP_NUM_THREADS=1
for m in s2_sign fd_w1 no_gphi g_off G0_off f0_W pi_off plant_dphi ref_aVb R_G; do
  /home/nathan/Source/negative-mass-venv314/bin/python -u static_amplitude.py check --cache=/home/nathan/Source/negative-mass-raw/I335-dh610/runs/lines --mutate=$m > /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mut/$m.log 2>&1
  echo "$m exit $?" >> /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mut.exits
done
/home/nathan/Source/negative-mass-venv314/bin/python static_amplitude.py mutations /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mut "" > /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mutations.log 2>&1
echo "mutations exit $?" >> /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mut.exits
touch /home/nathan/Source/negative-mass-raw/I335-dh610/runs/mut.done
