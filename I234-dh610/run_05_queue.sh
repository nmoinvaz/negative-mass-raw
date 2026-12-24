#!/bin/bash
# after run_04b: the eigj1drop mutation again on the driver that shows a failed Newton, then S3q at the declared settings on 197d08e
R=$HOME/Source/negative-mass-raw/I234-dh610
export TR_BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native TR_NICE=19 RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 TR_QD_TIMEOUT=7200
PY=$HOME/Source/negative-mass-venv314/bin/python
$(command -v wait-arriba) log -p '^exit queue' --timeout 900m $R/run_04b_s3q_diag.pid > $R/run_05_wait.log 2>&1
cd $HOME/Source/negative-mass-i234/phase2/radial
echo "start m_eigj1drop $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_05_queue.pid
mkdir -p $R/controls/eigj1drop2
$PY -I taylor_radial.py --raw=$R/controls/eigj1drop2 --ckpt=$R/ckpt --only=PE,E1 --mutate=eigj1drop > $R/run_05_m_eigj1drop.log 2> $R/run_05_m_eigj1drop.err
echo "exit m_eigj1drop $? $(date -Is)" >> $R/run_05_queue.pid
echo "start s3q $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_05_queue.pid
$PY -I taylor_radial.py --raw=$R --ckpt=$R/ckpt --only=S3Q > $R/run_05_s3q.log 2> $R/run_05_s3q.err
echo "exit s3q $? $(date -Is)" >> $R/run_05_queue.pid
echo "exit queue 0 $(date -Is)" >> $R/run_05_queue.pid
