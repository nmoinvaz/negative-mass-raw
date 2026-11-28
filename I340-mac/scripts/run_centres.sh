#!/bin/bash
# usage: run_centres.sh OUTROOT   (pairs of part 2: 11 centres x e = 12, 11, at most 2 at a time, nice 10; skips pairs whose rc file holds 0)
RAW="$HOME/Source/negative-mass-raw/I340-mac"
OUT="$1"
CODE="$HOME/Source/negative-mass-i340/notes/wormhole_evolution"
PY="$HOME/Source/negative-mass/.venv/bin/python"
export NUMBA_NUM_THREADS=1
one() {
  lab="$1"; e="$2"
  d="$OUT/$lab/h0.005/e$e"
  mkdir -p "$d/logs"
  if [ -f "$d/logs/member.rc" ] && [ "$(cat "$d/logs/member.rc")" = "0" ]; then exit 0; fi
  cd "$CODE" || exit 1
  nice -n 10 "$PY" settled_mass_rn.py --noise=0 --seed=0 member --h=0.005 --e="$e" --out="$d/member" --pstar="$RAW/pstore/$lab" > "$d/logs/member.log" 2> "$d/logs/member.err"
  echo $? > "$d/logs/member.rc"
}
export -f one
export RAW OUT CODE PY
for e in 12 11; do
  for lab in z0 p1e-14 m1e-14 p4e-14 m4e-14 p7e-14 m7e-14 p1e-13 m1e-13 p2e-13 m2e-13; do
    echo "$lab $e"
  done
done | xargs -P 2 -L 1 bash -c 'one $0 $1'
echo done > "$OUT/centres_done"
