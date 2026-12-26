#!/bin/bash
# plants for #345: plants.sh [FOLDER, default plants]; run from notes/warp of a checkout at the commit named in the folder README
set -u
RAW="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1
D=${1:-plants}
mkdir -p $RAW/$D
PY=~/Source/negative-mass-venv314/bin/python
nice -n 19 $PY -u conical_below.py --only=P1 --methods=W,L,A,R,S --slow=250 --logdir=$RAW/$D > $RAW/$D/P1.txt 2>&1; echo "exit $?" >> $RAW/$D/P1.txt
nice -n 19 $PY -u conical_below.py --only=P2n,P2c --methods=W,L,A,R,S --slow=20000 --logdir=$RAW/$D > $RAW/$D/P2.txt 2>&1; echo "exit $?" >> $RAW/$D/P2.txt
