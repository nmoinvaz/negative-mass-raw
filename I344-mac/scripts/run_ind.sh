#!/bin/sh
# usage: sh run_ind.sh <output log of the driver> <eps list> <outdir> [python]   (runs ind344.py baseline, no-sub, one-eps; baseline and no-sub together)
log=$1; eps=$2; out=$3; py=${4:-$HOME/Source/negative-mass/.venv/bin/python}
here=$(dirname "$0")/..
mkdir -p "$out"
( nice -n 10 "$py" "$here/ind344.py" "$log" --eps="$eps" > "$out/ind344_base.log" 2>&1; echo "base exit $?" >> "$out/ind_exits.txt" ) &
( nice -n 10 "$py" "$here/ind344.py" "$log" --eps="$eps" --mutate=no-sub > "$out/ind344_no-sub.log" 2>&1; echo "no-sub exit $?" >> "$out/ind_exits.txt" ) &
wait
nice -n 10 "$py" "$here/ind344.py" "$log" --eps="$eps" --mutate=one-eps > "$out/ind344_one-eps.log" 2>&1; echo "one-eps exit $?" >> "$out/ind_exits.txt"
echo done >> "$out/ind_exits.txt"
