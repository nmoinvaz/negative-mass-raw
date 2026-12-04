#!/bin/bash
# usage: run_stage.sh <jobs file> <worker index> <worker count> [<log root>]
# jobs file lines: <logdir under the log root>|<tag>|<script in phase2/nonradial>|<args>|<optional VAR=value environment>. Worker i takes lines with (lineno-1) % count == i.
# The log root defaults to logs (steps 1 and 2); step 3 passes ref6/logs. A job whose log exists is skipped (run_job.sh never overwrites).
# Each exit code goes to <log root>/exits.txt.
D=$HOME/Source/negative-mass-raw/I550-rpi5
RJ=$D/scripts/run_job.sh
LR=$D/${4:-logs}
export TMO=${TMO:-7200}
# CAP_S: no job starts once the logged per-start times of the whole task (logs/, dev/) sum to this many seconds.
CAP_S=${CAP_S:-21600}
used() { cat "$D"/logs/*/*.log "$D"/dev/*.log 2>/dev/null | grep -o "\[[0-9]*s\]$" | tr -d "[]s" | awk "{s+=\$1} END {print s+0}"; }
n=0
while IFS='|' read -r dir tag script args envs; do
  [ -z "$dir" ] && continue
  if [ $(( n % ${3:?} )) -eq "${2:?}" ]; then
    if [ "$(used)" -ge "$CAP_S" ]; then echo "$dir/$tag not started: compute cap $CAP_S s reached" >> "$LR/exits.txt"
    else
      mkdir -p "$LR/$dir"
      if [ -e "$LR/$dir/$tag.log" ]; then echo "$dir/$tag exists, skipped" >> "$LR/exits.txt"
      else
        # args hold no spaces inside a token, so word splitting is the intended parse
        env $envs $RJ "$LR/$dir" "$tag" "$script" $args
        echo "$dir/$tag exit $?" >> "$LR/exits.txt"
      fi
    fi
  fi
  n=$((n+1))
done < "${1:?}"
