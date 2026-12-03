#!/bin/bash
# Sourced by the stage scripts. run <logdir> <tag> <want> <cmd...> never overwrites a log, writes "# code <hash>" first
# and "exit N" last, appends one line to logs/exits.txt, and returns 0 when the exit status equals <want>
# (<want> = 1 for a mutation that must fire).
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
CODE=${CODE:-$HOME/Source/negative-mass-i535}
NR=$CODE/phase2/nonradial
PY=${PY:-$HOME/Source/negative-mass-venv314/bin/python}
RAWD=${RAWD:-$HOME/Source/negative-mass-raw}
R501=$RAWD/I501-rpi5/logs/t10
SNAPD=$RAWD/I6-mac/stars/snap
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
[ -z "$(git -C "$CODE" status --porcelain)" ] || { echo "code worktree is dirty"; exit 2; }
CODEHASH=$(git -C "$CODE" rev-parse --short HEAD)
mkdir -p "$HERE/logs"
echo "$(date -u +%FT%TZ) $(basename "$0") $CODEHASH" >> "$HERE/logs/code_commit.txt"
run() {
  local dir=$1 tag=$2 want=$3; shift 3
  mkdir -p "$HERE/$dir"
  local log=$HERE/$dir/$tag.log
  if [ -e "$log" ]; then echo "$dir/$tag exists, skipped" >> "$HERE/logs/exits.txt"; return 0; fi
  echo "# code $CODEHASH cmd: $*" > "$log"
  ( cd "$NR" && nice -n 10 "$@" ) >> "$log" 2>&1
  local rc=$?
  echo "exit $rc" >> "$log"
  echo "$dir/$tag exit $rc want $want" >> "$HERE/logs/exits.txt"
  [ "$rc" = "$want" ]
}
OWN="$PY indep_ownbg533.py"
TAIL="$PY indep_tail535.py"
