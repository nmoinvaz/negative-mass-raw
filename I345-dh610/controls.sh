#!/bin/bash
# controls for #345: controls.sh [FOLDER, default controls]; run from notes/warp of a checkout at the commit named in the folder README
set -u
RAW="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1
D=${1:-controls}
mkdir -p $RAW/$D
nice -n 19 ~/Source/negative-mass-venv314/bin/python -u conical_below.py --only=NONE --controls --logdir=$RAW/$D > $RAW/$D/controls.txt 2>&1; echo "exit $?" >> $RAW/$D/controls.txt
