#!/bin/bash
# usage: analyze_rec.sh OUTBASE ROOTS : `analyze` of the stored runs (log, err, rc beside OUTBASE)
out=$1; roots=$2
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$HOME/Source/negative-mass-i298/notes/wormhole_evolution" || exit 99
if [ -f "$out.log" ]; then i=1; while [ -f "$out.log.run$i" ]; do i=$((i + 1)); done; for x in log err rc; do [ -f "$out.$x" ] && mv "$out.$x" "$out.$x.run$i"; done; fi
$HOME/Source/negative-mass-venv314/bin/python settled_mass_delta_d56.py analyze --root=$roots --pstar=$HOME/Source/negative-mass-raw/I298-dh610/runs/pstar > "$out.log" 2> "$out.err"
echo $? > "$out.rc"
