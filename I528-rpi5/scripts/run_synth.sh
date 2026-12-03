#!/bin/bash
# Synthetic counter controls (planted zeros of det(A - sI), same box shape as the 1.30 box). usage: run_synth.sh <tag-suffix> <logdir>
# Each line must exit 0 (count as expected) except the three mutations, which must exit 1.
SUF=${1:?}; LOG=${2:?}
NR=${NR:-$HOME/Source/negative-mass-i528/phase2/nonradial}
PY=${PY:-$HOME/Source/negative-mass-venv314/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B="5e-5,1.5e-4,0.018,0.020"
cd "$NR" || exit 2
run(){ tag=$1; shift; nice -n 10 $PY indep_polar501_count.py --synth --n 400 --box $B --tag $tag --csv $LOG/$tag.csv "$@" > $LOG/$tag.log 2>&1; echo "$tag exit $?: $(grep -E '^(COUNT|TRACE)' $LOG/$tag.log | sed -E 's/^.*(winding|count) =/\1 =/')"; }
run syn0_$SUF            --zeros "2e-4,0.0191" --expect 0
run syn1_$SUF            --zeros "9.9e-5,0.0191" --expect 1
run syn2close_$SUF       --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2
run syn3_$SUF            --zeros "6e-5,0.0185;1e-4,0.019;1.4e-4,0.0195" --expect 3
run syn_out1e-6_$SUF     --zeros "4.9e-5,0.019;9.9e-5,0.0191" --expect 1
run syn_in1e-9_$SUF       --zeros "5.0001e-5,0.019;9.9e-5,0.0191" --expect 2
run syn_out1e-9_$SUF      --zeros "4.9999e-5,0.019;9.9e-5,0.0191" --expect 1
run syn3_lucheck_$SUF     --zeros "6e-5,0.0185;1e-4,0.019;1.4e-4,0.0195" --expect 3 --lucheck 20
run syn0_trace_$SUF       --zeros "2e-4,0.0191" --expect 0 --trace
run syn2close_trace_$SUF  --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2 --trace
run syn3_trace_$SUF       --zeros "6e-5,0.0185;1e-4,0.019;1.4e-4,0.0195" --expect 3 --trace
echo "--- mutations and the declared limit of the trace count (each must exit 1)"
run syn_out1e-9_trace_$SUF --zeros "4.9999e-5,0.019;9.9e-5,0.0191" --expect 1 --trace
run syn2close_tsign_$SUF  --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2 --trace --mutate tsign
run syn2close_tcoarse_$SUF --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2 --trace --mutate tcoarse
run syn2close_orient_$SUF --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2 --mutate orient
run syn2close_coarse_$SUF --zeros "9.9e-5,0.0191;9.93e-5,0.01912" --expect 2 --mutate coarse
run syn_out1e-9_coarse_$SUF --zeros "4.9999e-5,0.019;9.9e-5,0.0191" --expect 1 --mutate coarse
run syn3_nosign_$SUF      --zeros "6e-5,0.0185;1e-4,0.019;1.4e-4,0.0195" --expect 3 --lucheck 20 --mutate nosign
run syn3_eqrot_$SUF       --zeros "6e-5,0.0185;1e-4,0.019;1.4e-4,0.0195" --expect 3 --lucheck 20 --mutate eqrot
