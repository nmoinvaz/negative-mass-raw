#!/bin/bash
# Logs load, available memory and the rss of this task's processes once a minute. Reports only; stops nothing.
HERE=$(cd "$(dirname "$0")" && pwd)
while true; do
  echo "$(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rss_kB $(ps -eo rss,args | awk '/negative-mass-venv314\/bin\/python -u (scan_canonical|crossing|strongfield)/{printf "%s ", $1}')" >> "$HERE/memwatch.log"
  sleep 60
done
