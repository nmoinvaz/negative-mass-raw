#!/bin/bash
# #141 amendment 1 on dh610: lscale at P = 200 (full sizes), then the sigma R = 16 size, P = 340 and 320 panels.
# One solve at a time, one thread, nice 10; each waits for 20 GB available. A log is never overwritten.
. "$(dirname "$0")/lib.sh"
cd "$WT" || exit 1
echo "$(date -u +%FT%TZ) run2 start, code $(git rev-parse HEAD)" >> "$RAW/run.log"
sampler & SPID=$!
run shift_p200_lscale 10800 $T --part=shift --sigmas=8 --p=8:200 --npan=160 --mutate=lscale
run planted_p340 10800 $T --part=planted --sigmas=16 --p=16:340 --npan=320
run planted_p340_half 10800 $T --part=planted --sigmas=16 --p=16:340 --npan=320 --mutate=half
run_stop1 shift_p340_lscale1 21600 'a = 0.5 m = 0.5: top' $T --part=shift --sigmas=16 --p=16:340 --npan=320 --mutate=lscale
pf=$(sed -n 's/^shift_p340_lscale1 rc=.* first_line_s=\(-\?[0-9]*\)$/\1/p' "$RAW/run.log" | tail -1)
if [ -n "$pf" ] && [ "$pf" -ge 0 ] && [ "$pf" -le 9000 ]; then
  run shift_p340 36000 $T --part=shift --sigmas=16 --p=16:340 --npan=320
else
  echo "shift_p340 not started: pilot first line at '${pf}' s is missing or over 9000 s" >> "$RAW/run.log"
fi
echo "$(date -u +%FT%TZ) run2 done" >> "$RAW/run.log"
kill "$SPID" 2>/dev/null
