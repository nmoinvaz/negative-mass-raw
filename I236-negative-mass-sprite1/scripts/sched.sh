#!/bin/bash
# runs jobs_queue3.txt keeping at most 4 bounce_complex.py processes
cd ~/out236
while read -r line; do
  [ -z "$line" ] && continue
  while [ "$(pgrep -fc 'python bounce_complex.py')" -ge 4 ]; do sleep 5; done
  ./run_job.sh $line &
  sleep 3
done < jobs_queue3.txt
wait
