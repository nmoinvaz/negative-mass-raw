#!/bin/bash
# usage: run_muts.sh OUTDIR PREFIX CACHE [MUTATIONS...]   (default: all)
out=$1; pre=$2; cache=$3; shift 3
muts="$@"; [ -z "$muts" ] && muts="chart_clip anchor1 rs_one kappa_off th_noF th_nophi th_asign dm_noT jump_off xform_p xform_q mode_khat mode_dF0 s_shift row_nors cf_nudge ctl_ref plant_ref"
run=$HOME/out338/dev/run_member.sh
jobs=""
for m in $muts; do
  jobs="$jobs $m:ctl"
  for t in -10 -3 -0.5 -0.1 -0.01; do jobs="$jobs $m:$t"; done
done
echo $jobs | tr ' ' '\n' | xargs -P4 -I{} bash -c 'j={}; m=${j%%:*}; t=${j##*:}; if [ "$t" = ctl ]; then '$run' '$out' '$pre' '$cache' $m control "" -1.5,-0.3,schw; else '$run' '$out' '$pre' '$cache' $m chart,plant,classes $t; fi'
for m in $muts; do cat $out/${pre}${m}_ctl_*.log $out/${pre}${m}_-*.log > $out/${pre}${m}.log 2>/dev/null; done
echo done > $out/${pre}muts.done
