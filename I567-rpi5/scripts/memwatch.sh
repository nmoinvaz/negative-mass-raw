#!/bin/bash
# reports only: every 5 min the resident size and cpu of the I567 python jobs and the load; nothing is stopped
HERE=$(cd "$(dirname "$0")/.." && pwd)
while true; do
  echo "$(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) mem_free_MB $(free -m | awk 'NR==2{print $7}') $(ps -eo rss,pcpu,args --no-headers | awk '/ksheet567|chain559|mut568/ && !/awk/ {printf "[%d MB %s%% %s %s] ", $1/1024, $2, $4, $5}')" >> "$HERE/logs/memwatch.log"
  sleep 300
done
