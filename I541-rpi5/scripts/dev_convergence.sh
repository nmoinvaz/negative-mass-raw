#!/bin/bash
# development convergence study: five builds and B13 pairs; the backgrounds go to $DEVD (not committed, 1-3 s to rebuild).
DEVD=${DEVD:?set DEVD to a scratch folder}
RAW=$HOME/Source/negative-mass-raw
NR=${NR:-$HOME/Source/negative-mass-i541/phase2/nonradial}
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$NR" || exit 2
G=$RAW/I532-rpi5/data/minibs_R130.npz
for cfg in "120 16 0.25" "150 16 0.25" "120 20 0.25" "150 20 0.2" "120 16 0.2"; do
  set -- $cfg
  echo "== build R=$1 p=$2 hp=$3"
  nice -n 10 $PY indep_bg541.py --mode build --R $1 --p $2 --hp $3 --guess $G --out $DEVD/dev_R$1_p$2_h$3.npz 2>&1 | tail -2
done
for pair in "R120_p16_h0.25 R120_p20_h0.25" "R120_p16_h0.25 R120_p16_h0.2" "R120_p16_h0.25 R150_p16_h0.25" "R120_p16_h0.25 R150_p20_h0.2"; do
  set -- $pair
  echo "=== dev_$1 vs dev_$2"
  nice -n 10 $PY indep_bg541_check.py --b13 $DEVD/dev_$1.npz $DEVD/dev_$2.npz --info 2>&1 | tail -8
done
for o in minibs_R130 minibs_R150; do
  echo "=== dev_R120_p16_h0.25 vs old $o"
  nice -n 10 $PY indep_bg541_check.py --b13 $DEVD/dev_R120_p16_h0.25.npz $RAW/I532-rpi5/data/$o.npz --info 2>&1 | tail -8
done
