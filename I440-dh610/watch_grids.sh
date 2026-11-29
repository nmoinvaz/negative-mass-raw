#!/bin/bash
# watch_grids.sh: one line per 30 minutes (until both grid runs have an .rc): time, load, the grids' k lines so far, resident set and cpu of the processes of mine. Reports only; nothing is stopped for memory.
RAW=$(cd "$(dirname "$0")" && pwd)
while true; do
  { date +%Y-%m-%dT%H:%M:%S; uptime; for g in run_02_evals_G1 run_03_evals_G2; do echo "$g: $(grep -c 'k = ' $RAW/$g.log 2>/dev/null) k-lines, last: $(grep 'k = ' $RAW/$g.log 2>/dev/null | tail -1 | cut -c1-60)"; done
    ps -eo pid,etime,rss,pcpu,args | grep 'order10.py' | grep -v grep | grep -v runrec | grep -v 'time -v' | cut -c1-120; } >> $RAW/watch_grids.log
  [ -f $RAW/run_02_evals_G1.rc ] && [ -f $RAW/run_03_evals_G2.rc ] && break
  sleep 1800
done
