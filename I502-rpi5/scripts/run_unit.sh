#!/bin/bash
# Usage: run_unit.sh NAME DIR 'COMMAND ARGS'   -- runs the command detached as a systemd user unit nm-i502-NAME (nice 10, one thread),
# stdout+stderr to DIR/NAME.log, exit status to DIR/NAME.rc. PY, NR, R502 (this folder) and CP_SNAP are set; RAW is left unset on purpose (compact_polar.py reads it as the I6-mac folder).
NAME=$1; DIR=$(realpath "$2"); CMD=$3
R502=$HOME/Source/negative-mass-raw/I502-rpi5
export PY=$HOME/Source/negative-mass-venv314/bin/python NR=$HOME/Source/negative-mass-i502/phase2/nonradial
[ -e "$DIR/$NAME.log" ] && { echo "refusing to overwrite $DIR/$NAME.log" >&2; exit 3; }
systemd-run --user --unit=nm-i502-$NAME --collect --property=Nice=10 --setenv=OMP_NUM_THREADS=1 --setenv=OPENBLAS_NUM_THREADS=1 \
  --setenv=PY=$PY --setenv=NR=$NR --setenv=R502=$R502 --setenv=CP_SNAP=$HOME/Source/negative-mass-raw/I6-mac/stars/snap --working-directory=$NR \
  bash -c "date -Is > $DIR/$NAME.start; $CMD > $DIR/$NAME.log 2>&1; echo \$? > $DIR/$NAME.rc; date -Is > $DIR/$NAME.end"
