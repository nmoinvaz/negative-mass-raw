#!/usr/bin/env bash
# the run of record of #433: one process at nice 10, from the committed script (50fc0db)
cd /home/nathan/Source/negative-mass-i433/notes/warp
/usr/bin/time -v -o /home/nathan/Source/negative-mass-raw/I433-rpi5/logs/time.txt nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python conical_closure_ind_k13.py \
  --sercache=/home/nathan/Source/negative-mass-raw/I433-rpi5/logs/ser13.txt --logdir=/home/nathan/Source/negative-mass-raw/I433-rpi5/logs --table=/home/nathan/Source/negative-mass-raw/I433-rpi5/logs/table.txt > /home/nathan/Source/negative-mass-raw/I433-rpi5/logs/record.log 2> /home/nathan/Source/negative-mass-raw/I433-rpi5/logs/record.err
echo $? > /home/nathan/Source/negative-mass-raw/I433-rpi5/logs/record.rc
