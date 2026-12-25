#!/bin/bash
# one real point of #345: real.sh KEY METHODS [extra conical_below.py options]; run from notes/warp
set -u
RAW="$(cd "$(dirname "$0")" && pwd)"
KEY=$1; METHODS=$2; shift 2
export OMP_NUM_THREADS=1
OUT=$RAW/real/${KEY}_${METHODS//,/}
nice -n 19 ~/Source/negative-mass-venv314/bin/python -u conical_below.py --only=$KEY --methods=$METHODS --s0dir=$RAW/s0 --logdir=$RAW/real "$@" > $OUT.txt 2>&1; echo "exit $?" >> $OUT.txt
