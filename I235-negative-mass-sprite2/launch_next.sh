#!/bin/bash
cd ~/out235/raw/I235-negative-mass-sprite2
# when the three dev_03 runs are done: queue_03 and the two ln P runs
while [ ! -f dev_03_floor1e-3.rc ] || [ ! -f dev_03_floor1e-2.rc ] || [ ! -f dev_03_floor1e-1.rc ]; do sleep 5; done
setsid nohup ./queue_03.sh >/dev/null 2>&1 &
setsid nohup ./dev_04_logp.sh logp_default >/dev/null 2>&1 &
setsid nohup ./dev_04_logp.sh logp_f1e-2 arcfloor=1e-2 >/dev/null 2>&1 &
