#!/bin/bash
# Logs only: rss of python processes running irrotational.py, load and available memory, once a minute.
HERE=$(cd "$(dirname "$0")" && pwd)
while true; do
  echo "$(date -Is) $(uptime | sed 's/.*load average: //') avail_MB=$(free -m | awk '/Mem:/{print $7}') rss_kB=$(ps -eo rss,args | awk '/irrotational.py/ && !/awk/{s+=$1} END{print s+0}')" >> "$HERE/memwatch.log"
  sleep 60
done
