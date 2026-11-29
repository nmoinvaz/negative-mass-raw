#!/bin/bash
# launch_px.sh BASIS: the planted-relation and perturbed-basis check of BASIS (X1, X2, X3) at d = 640 on the planted f9 (no grid data is read), as a transient user unit nm-i440-PXn (nice 10)
# through runrec.sh as RAW/run_06x_planted_BASIS.{log,err,rc,time,env}
set -eu
RAW=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass-venv314/bin/python
WT=$HOME/Source/negative-mass-i440/notes/wormhole_largeD
b=$1
systemd-run --user --unit="nm-i440-P$b" --collect --property=Nice=10 --working-directory="$WT" --setenv=OMP_NUM_THREADS=1 \
  "$RAW/runrec.sh" "run_06x_planted_$b" "$PY" -I order10.py pslq --no-real --bases="$b" --load="$RAW/dev_planted_f9.json"
