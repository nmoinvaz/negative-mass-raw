#!/bin/bash
cd ~/out249
while [ ! -f runs/xargs2.done ]; do sleep 5; done
cat jobsA.txt | xargs -P4 -L1 ./run_job.sh
cat jobsB.txt | xargs -P4 -L1 ./run_job.sh
cat jobsC.txt | xargs -P4 -L1 ./run_job.sh
./run_job.sh members_all members $HOME/out249/runs/counts
echo done > runs/driver.done
