#!/bin/bash
# Official #529 suite in the order of the README: derivation checks, planted stars (stop if a clean one fails), the two
# real stars, then the snapshot comparison. Exit codes and wall times go to logs/exit_codes.txt, tracebacks to
# logs/stderr.txt; every log is kept and none is overwritten (the run script opens logs and results with mode 'x').
# usage: systemd-run --user --unit=nm-i529-suite --property=Nice=10 bash scripts/launch_I529.sh   (from the raw folder)
WT=$HOME/Source/negative-mass-i529/phase2/nonradial
RAWD=$HOME/Source/negative-mass-raw/I529-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WT" || exit 2
mkdir -p "$RAWD/logs" "$RAWD/data"
git rev-parse HEAD >> "$RAWD/logs/code_commit.txt"

run() {
  local kind=$1; shift
  local t0=$(date +%s)
  "$PY" indep_star529_run.py --run="$kind" "$@" --log-dir "$RAWD/logs/$kind" --out-dir "$RAWD/data" >/dev/null 2>>"$RAWD/logs/stderr.txt"
  local rc=$?
  echo "$(date -u +%FT%TZ) exit $rc wall $(( $(date +%s) - t0 )) s: $kind $*" >> "$RAWD/logs/exit_codes.txt"
  return $rc
}
stop() { echo "$(date -u +%FT%TZ) STOP: $1" >> "$RAWD/logs/exit_codes.txt"; exit 3; }

run eqs || stop "clean derivation checks failed"
for m in hand_q kg_half a2 gen; do run eqs --mutate=$m; done
run planted || stop "clean planted run failed"
for m in bgq bglam komar_half shoot_mu n_coarse; do run planted --mutate=$m; done
for a in 1.10 1.30; do run real --alpha=$a; done
for a in 1.10 1.30; do
  for m in qeps lameps bgq bglam fl_sign scale_q bvp_q komar_half rich_odd r_short seed_big n_coarse; do
    run real --alpha=$a --mutate=$m
  done
done
for a in 1.10 1.30; do run compare --alpha=$a; done
for a in 1.10 1.30; do
  for m in qeps lameps bgq bglam; do run compare --alpha=$a --mutate=$m; done
done
echo "$(date -u +%FT%TZ) DONE" >> "$RAWD/logs/exit_codes.txt"
