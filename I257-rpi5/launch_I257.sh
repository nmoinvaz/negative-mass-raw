#!/usr/bin/env bash
# launch_I257.sh LIST: run the jobs of LIST one at a time at nice 10. A line is "job mutation limit": mutation "-" for none,
# limit in seconds (0 for none). A job whose json exists is skipped. Exit codes and times go to status.log.
set -u
RAW=$(cd "$(dirname "$0")" && pwd)
LIST=$(realpath "$1")
W=${W:-$HOME/Source/negative-mass-i257/notes/wormhole_evolution}
PY=$HOME/Source/negative-mass-venv314/bin/python
I226=$HOME/Source/negative-mass-raw/I226-rpi5
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
exec 9<"$0"
flock -n 9 || { echo "a queue already runs" >&2; exit 3; }
mkdir -p "$RAW/runs" "$RAW/logs"
echo "$(date -Is) start $(basename "$LIST") script ${CODE:-$(git -C "$W" rev-parse --short HEAD)} from $W sha256 $(sha256sum "$W/constraint_flux.py" | cut -c1-12)" >> "$RAW/status.log"
cd "$W" || exit 4
while read -r job mutate limit; do
    [ -n "$job" ] || continue
    name=$job
    extra=()
    if [ "$mutate" != "-" ]; then
        name=$job@$mutate
        extra=(--mutate="$mutate")
    fi
    [ -e "$RAW/runs/$name.json" ] && continue
    t0=$(date +%s)
    timeout "$limit" nice -n 10 "$PY" constraint_flux.py run --job="$job" --i226="$I226" --out="$RAW/runs" "${extra[@]}" > "$RAW/logs/$name.log" 2>&1
    rc=$?
    echo "$(date -Is) $name rc=$rc secs=$(($(date +%s) - t0))" >> "$RAW/status.log"
done < "$LIST"
echo "$(date -Is) end $(basename "$LIST")" >> "$RAW/status.log"
