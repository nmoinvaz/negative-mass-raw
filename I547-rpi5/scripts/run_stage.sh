#!/bin/bash
# usage: run_stage.sh <jobs file> <worker index> <worker count>
# jobs file lines: <logdir under logs/>|<tag>|<script in phase2/nonradial>|<args>. Worker i takes lines with (lineno-1) % count == i.
# A job whose log exists is skipped (run_job.sh never overwrites). Each exit code goes to logs/exits.txt.
D=$HOME/Source/negative-mass-raw/I547-rpi5
RJ=$D/scripts/run_job.sh
export TMO=${TMO:-7200}
# CAP_S: no job starts once the logged per-start times of the whole task (logs/ and dev/) sum to this many seconds.
CAP_S=${CAP_S:-23400}
used() { cat "$D"/logs/*/*.log "$D"/dev/*.log 2>/dev/null | grep -o '\[[0-9]*s\]$' | tr -d '[]s' | awk '{s+=$1} END {print s+0}'; }
n=0
while IFS='|' read -r dir tag script args; do
  [ -z "$dir" ] && continue
  if [ "$(used)" -ge "$CAP_S" ]; then echo "$dir/$tag not started: compute cap $CAP_S s reached" >> "$D/logs/exits.txt"; n=$((n+1)); continue; fi
  if [ $(( n % ${3:?} )) -eq "${2:?}" ]; then
    mkdir -p "$D/logs/$dir"
    if [ -e "$D/logs/$dir/$tag.log" ]; then echo "$dir/$tag exists, skipped" >> "$D/logs/exits.txt"
    else
      # args hold no spaces inside a token, so word splitting is the intended parse
      $RJ "$D/logs/$dir" "$tag" "$script" $args
      echo "$dir/$tag exit $?" >> "$D/logs/exits.txt"
    fi
  fi
  n=$((n+1))
done < "${1:?}"
