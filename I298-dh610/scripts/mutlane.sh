#!/bin/bash
# usage: mutlane.sh OUTDIR ROOTS PSTARDIR SPEC... : for each SPEC = NAME or NAME@CASES, the analysis of the stored runs under ROOTS (comma separated) with --mutate=NAME (NAME.an.{log,err,rc})
# and the planted checks with --mutate=NAME (NAME.pl.{log,err,rc}; --cases=CASES, none when no @CASES), one after another; an earlier log is kept as .run<i>.
out=$1; roots=$2; ps=$3; shift 3
mkdir -p "$out"
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$HOME/Source/negative-mass-i298/notes/wormhole_evolution" || exit 99
PY=$HOME/Source/negative-mass-venv314/bin/python
keep() { local base=$1; if [ -f "$base.rc" ]; then i=1; while [ -f "$base.log.run$i" ]; do i=$((i + 1)); done; for x in log err rc; do [ -f "$base.$x" ] && mv "$base.$x" "$base.$x.run$i"; done; fi; }
for spec in "$@"; do
  name=${spec%@*}; cases=none; [ "$spec" != "$name" ] && cases=${spec#*@}
  keep "$out/$name.an"; timeout 7200 $PY settled_mass_delta_d56.py analyze --root=$roots --pstar=$ps --mutate=$name > "$out/$name.an.log" 2> "$out/$name.an.err"; echo $? > "$out/$name.an.rc"
  keep "$out/$name.pl"; timeout 7200 $PY settled_mass_delta_d56.py planted --cases=$cases --mutate=$name > "$out/$name.pl.log" 2> "$out/$name.pl.err"; echo $? > "$out/$name.pl.rc"
done
