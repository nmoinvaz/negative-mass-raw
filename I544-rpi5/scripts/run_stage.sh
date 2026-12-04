#!/bin/bash
# usage: run_stage.sh <jobs file> <worker index> <worker count>
# jobs file lines: <logdir under logs/>|<tag>|<script in phase2/nonradial>|<args>. Worker i takes lines with (lineno-1) % count == i.
# A job whose log exists is skipped (run_job.sh never overwrites). Each exit code goes to logs/exits.txt.
D=$HOME/Source/negative-mass-raw/I544-rpi5
RJ=$D/scripts/run_job.sh
export TMO=${TMO:-7200}
n=0
while IFS='|' read -r dir tag script args; do
  [ -z "$dir" ] && continue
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
