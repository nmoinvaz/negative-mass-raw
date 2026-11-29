#!/bin/sh
# usage: nohup sh run_record.sh > run_record.out 2>&1 &
# the runs of record of #378: two quadrature grids, the exact stage, the numeric+PSLQ+table stage, then the mutation queue.
# two lanes, so at most 2 processes of mine at a time, nice 10; one log, err and rc per job, numbered, never overwritten
RAW="$HOME/Source/negative-mass-raw/I378-mac"
SRC="$HOME/Source/negative-mass-i378/notes/wormhole_largeD"
PY="$HOME/Source/negative-mass/.venv/bin/python"
job() {
  name="$1"; shift
  if [ -e "$RAW/$name.log" ]; then echo "refusing to overwrite $name.log"; exit 1; fi
  (cd "$SRC" && nice -n 10 "$PY" "$@" > "$RAW/$name.log" 2> "$RAW/$name.err"; echo $? > "$RAW/$name.rc")
}
waitfor() { while [ ! -f "$RAW/$1" ]; do sleep 15; done; }
git -C "$SRC" rev-parse HEAD > "$RAW/record_commit.txt"
date -u +%Y-%m-%dT%H:%M:%SZ > "$RAW/record_start.txt"
(
  job masters_145 order9_reduce_num.py values --grid=80,1,4,34,145 --out="$RAW/masters_145.json"
  waitfor masters_150.rc
  job run_02_num order9_reduce.py num pslq table --masters="$RAW/masters_145.json" --masters2="$RAW/masters_150.json" --digits=100 --out="$RAW/table_270.json" --stats="$RAW/stats_270.json"
) &
(
  waitfor devA_sol_perturb.rc
  job masters_150 order9_reduce_num.py values --grid=96,1,3,36,150 --out="$RAW/masters_150.json"
  job run_01_exact order9_reduce.py exact w7 --nq=45
) &
wait
date -u +%Y-%m-%dT%H:%M:%SZ > "$RAW/record_phase1.done"
if [ "$(cat "$RAW/masters_145.rc" "$RAW/masters_150.rc" | tr -d '\n')" = "00" ]; then
  PREFIX=ctl NPAR=2 MASTERS="$RAW/masters_145.json" MASTERS2="$RAW/masters_150.json" sh "$RAW/ctl_queue.sh"
fi
date -u +%Y-%m-%dT%H:%M:%SZ > "$RAW/record_end.txt"
