#!/bin/bash
# usage: planted1.sh OUTDIR TAG CASES [MUTATION] : one `planted` run (the D = 6 cases take the lock of the D = 6, h = 0.00125 chains), log, err, rc in OUTDIR
out=$1; tag=$2; cases=$3; mutation=${4:-}
mkdir -p "$out"
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
cd "$HOME/Source/negative-mass-i298/notes/wormhole_evolution" || exit 99
args="planted --cases=$cases"; [ -n "$mutation" ] && args="$args --mutate=$mutation"
run() { timeout 7200 $HOME/Source/negative-mass-venv314/bin/python settled_mass_delta_d56.py $args > "$out/$tag.log" 2> "$out/$tag.err"; echo $? > "$out/$tag.rc"; }
case "$cases" in
  *6G*|*6W*) exec 9> "$HOME/Source/negative-mass-raw/I298-dh610/scripts/heavy.lock"; flock 9; while pgrep -f "settled_mass_delta_d56.py job --n=4 --k=2" > /dev/null; do sleep 15; done; run ;;
  *) run ;;
esac
