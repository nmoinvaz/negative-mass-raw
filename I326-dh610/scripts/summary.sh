#!/bin/bash
# usage: summary.sh   one line per run directory of runs/: name, rc, wall, peak memory, start (written to runs/SUMMARY.txt)
cd "$HOME/Source/negative-mass-raw/I326-dh610/runs" || exit 1
printf "%-34s %-6s %10s %10s  %s\n" run rc wall_s maxrss_MB start
for d in */; do d=${d%/}; [ -e "$d/job.rc" ] || continue
  rc=$(cut -d= -f2 "$d/job.rc"); w=$(grep "Elapsed (wall" "$d/job.time" | sed 's/.*: //'); m=$(grep "Maximum resident" "$d/job.time" | awk '{print int($NF/1024)}'); st=$(cut -d' ' -f2 "$d/job.start")
  s=$(echo "$w" | awk -F: '{if (NF==3) print $1*3600+$2*60+$3; else print $1*60+$2}')
  printf "%-34s %-6s %10.0f %10s  %s\n" "$d" "$rc" "$s" "$m" "$st"
done
