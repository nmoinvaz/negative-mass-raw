#!/bin/bash
# Runs the fns11 part, each fns11 mutation alone, and --controls, one process at a time, from the repository root.
# usage: launch_i88.sh <wait-file-or-empty>   (waits until the file exists, then starts)
REPO=$HOME/Source/negative-mass-i88
OUT=$HOME/Source/negative-mass-raw/I88-rpi5/run
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$REPO" || exit 1
mkdir -p "$OUT"
if [ -n "$1" ]; then while [ ! -e "$1" ]; do sleep 5; done; fi
echo "$(date -Is) start commit $(git rev-parse --short HEAD) dirty=$(git status --short | wc -l)" >> "$OUT/launch.log"
run() {  # name, args...
    name=$1; shift
    echo "$(date -Is) start $name: $*" >> "$OUT/launch.log"
    nice -n 10 /usr/bin/time -v "$PY" notes/warp/frank_loss.py "$@" > "$OUT/$name.log" 2> "$OUT/$name.time"
    echo $? > "$OUT/$name.rc"
    echo "$(date -Is) end $name rc=$(cat "$OUT/$name.rc")" >> "$OUT/launch.log"
}
run fns11 --part=fns11
for m in sigma chisign conj frame conf trk lower norm boost tangent; do
    run "mut_$m" --part=fns11 "--mutate=$m"
done
run controls --controls
echo "$(date -Is) done" >> "$OUT/launch.log"
