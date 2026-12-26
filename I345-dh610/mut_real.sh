#!/bin/bash
# a mutation at real point 1 of #345: mut_real.sh NAME METHODS [extra conical_below.py options]; run from notes/warp
set -u
RAW="$(cd "$(dirname "$0")" && pwd)"
NAME=$1; METHODS=$2; shift 2
export OMP_NUM_THREADS=1
OUT=$RAW/real/mut_${NAME}_real1
mkdir -p $OUT
nice -n 19 ~/Source/negative-mass-venv314/bin/python -u conical_below.py --only=real1 --methods=$METHODS --mutate=$NAME --s0dir=$RAW/s0 --logdir=$OUT "$@" > $OUT.txt 2>&1; echo "exit $?" >> $OUT.txt
