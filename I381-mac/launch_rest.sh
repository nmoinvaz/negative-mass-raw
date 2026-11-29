#!/bin/zsh
# The other seven records of #381, two at a time (the pilot G_B0.2_h0.005_m is already done).
HERE=${0:A:h}
jobs_list=("0.2 0.005 p" "0.2 0.01 m" "0.2 0.01 p" "0.175 0.005 m" "0.175 0.005 p" "0.175 0.01 m" "0.175 0.01 p")
i=0
for j in $jobs_list; do
  $HERE/run_record.sh ${=j} &
  i=$((i+1))
  [[ $((i % 2)) -eq 0 ]] && wait
done
wait
echo done > $HERE/runs/launch_rest.done
