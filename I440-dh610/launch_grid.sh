#!/bin/bash
# launch_grid.sh GRID RUNNAME [--resume]: starts `order10.py evals --grids=GRID` as a transient user unit nm-i440-GRID (nice 10, one process, OMP_NUM_THREADS=1) through runrec.sh
# as RAW/RUNNAME.{log,err,rc,time,env}; the chain's checkpoint and partial results go to $STATE (outside every repository). A resume uses a new RUNNAME (runrec.sh never overwrites).
set -eu
RAW=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/negative-mass-venv314/bin/python
WT=$HOME/Source/negative-mass-i440/notes/wormhole_largeD
STATE=$HOME/Source/negative-mass-i440-state
mkdir -p "$STATE"
grid=$1; run=$2; shift 2
extra=${*:-}
[ -e "$RAW/$grid.json" ] && { echo "refusing to overwrite $RAW/$grid.json" >&2; exit 2; }
systemd-run --user --unit="nm-i440-$grid" --collect --property=Nice=10 --working-directory="$WT" --setenv=OMP_NUM_THREADS=1 \
  "$RAW/runrec.sh" "$run" "$PY" -I order10.py evals --grids="$grid" --save="$RAW/$grid.json" --ckpt-dir="$STATE" $extra
