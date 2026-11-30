#!/bin/bash
# reports only: MemAvailable, swap used, this issue's processes' RSS every 30 s; stops when the file given as $2 exists
out=$1; stop=$2
[ -e "$out" ] || echo "time,mem_available_gb,swap_used_gb,i397_rss_gb,i397_procs,load1" > "$out"
while [ ! -e "$stop" ]; do
  ma=$(awk '/MemAvailable/{printf "%.2f",$2/1048576}' /proc/meminfo)
  su=$(awk '/SwapTotal/{t=$2}/SwapFree/{f=$2}END{printf "%.2f",(t-f)/1048576}' /proc/meminfo)
  r=$(ps -eo rss,args | awk '/python.*(settled_mass_prompt_edge0025|settled_mass_b_stall_jobs|settled_mass_b.py stallscan)/ && !/awk/ {s+=$1;n++} END{printf "%.2f,%d", s/1048576, n+0}')
  echo "$(date +%FT%T),$ma,$su,$r,$(cut -d' ' -f1 /proc/loadavg)" >> "$out"
  sleep 30
done
