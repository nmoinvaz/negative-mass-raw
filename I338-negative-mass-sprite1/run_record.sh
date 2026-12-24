#!/bin/bash
# Runs of record for #338: control, then chart and plant, then classes, then the mutations.
# usage: run_record.sh RAWDIR   (RAWDIR = the I338-negative-mass-sprite1 folder)
export NUMBA_CACHE_DIR=$HOME/out338/numba_cache OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
raw=$1; runs=$raw/runs; cache=$raw/cache
mkdir -p $runs $cache
cd $HOME/w338/notes/black_universe
py="nice -n 10 $HOME/venv/bin/python static_c1_classes.py"
one() { # name logname stage members cmembers mut
  args="check --stage=$3 --cache=$cache"
  [ -n "$4" ] && args="$args --members=$4"
  [ -n "$5" ] && args="$args --cmembers=$5"
  [ -n "$6" ] && args="$args --mutate=$6 --keep-going"
  $py $args > $runs/$2.log 2> $runs/$2.err; echo $? > $runs/$2.rc
}
export -f one; export runs cache py
gate() { for f in "$@"; do [ "$(cat $f 2>/dev/null)" = 0 ] || { echo "GATE FAILED: $f"; exit 1; }; done; }
date -u +%FT%TZ > $runs/started
# 1. control
printf "%s\n" -1.5 -0.3 schw | xargs -P3 -I{} bash -c 'one x control_{} control "" {} ""'
gate $runs/control_-1.5.rc $runs/control_-0.3.rc $runs/control_schw.rc
# 2. chart and plant at the five
printf "%s\n" -10 -3 -0.5 -0.1 -0.01 | xargs -P4 -I{} bash -c 'one x chartplant_{} chart,plant {} "" ""'
gate $runs/chartplant_-10.rc $runs/chartplant_-3.rc $runs/chartplant_-0.5.rc $runs/chartplant_-0.1.rc $runs/chartplant_-0.01.rc
# 3. classes at the five
printf "%s\n" -10 -3 -0.5 -0.1 -0.01 | xargs -P4 -I{} bash -c 'one x classes_{} classes {} "" ""'
cat $runs/control_-1.5.log $runs/control_-0.3.log $runs/control_schw.log $runs/chartplant_-10.log $runs/chartplant_-3.log $runs/chartplant_-0.5.log $runs/chartplant_-0.1.log $runs/chartplant_-0.01.log \
    $runs/classes_-10.log $runs/classes_-3.log $runs/classes_-0.5.log $runs/classes_-0.1.log $runs/classes_-0.01.log > $runs/base.log
date -u +%FT%TZ > $runs/classes_done
# 4. mutations, each once: control members, then the five (all stages, --keep-going)
muts="chart_clip anchor1 rs_one kappa_off th_noF th_nophi th_asign dm_noT jump_off xform_p xform_q mode_khat mode_dF0 s_shift row_nors cf_nudge ctl_ref plant_ref"
for m in $muts; do
  echo "$m ctl"; for t in -10 -3 -0.5 -0.1 -0.01; do echo "$m $t"; done
done | xargs -P4 -L1 bash -c 'if [ "$1" = ctl ]; then one x mut_$0_ctl control "" -1.5,-0.3,schw $0; else one x mut_$0_$1 chart,plant,classes $1 "" $0; fi'
for m in $muts; do cat $runs/mut_${m}_ctl.log $runs/mut_${m}_-10.log $runs/mut_${m}_-3.log $runs/mut_${m}_-0.5.log $runs/mut_${m}_-0.1.log $runs/mut_${m}_-0.01.log > $runs/mut_$m.log; done
cp $runs/base.log $runs/mut_base.log
date -u +%FT%TZ > $runs/finished
