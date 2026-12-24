#!/bin/sh
# the controls on the final code, after the runs of record; at most four processes
R=$HOME/out290/raw/I290-negative-mass-sprite1/runs
while [ $(ls $R/*.rc 2>/dev/null | wc -l) -lt 6 ]; do sleep 10; done
cd $HOME/w290/notes/wormhole_evolution || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
m() { n=$1; shift; echo "nice -n 10 $HOME/venv/bin/python second_sheet.py run $* > $R/mut/$n.log 2>&1; echo rc=\$? > $R/mut/$n.rc"; }
{
m ref_pert_ref --only=ref --mutate=ref_pert
m scan_a --only=ref --mutate=scan_a
m ref_box --only=ref --mutate=ref_box
m first_sheet_e --only=ellis --sector=4,even --mutate=first_sheet
m ref_pert_e4 --only=ellis --sector=4,even --mutate=ref_pert
m ref_pert_e5 --only=ellis --sector=5,odd --mutate=ref_pert
m x1_shift --only=ellis --sector=5,odd --mutate=x1_shift
m shift_off_e --only=ellis --sector=4,odd --mutate=shift_off
m coarse_e --only=ellis --sector=4,even --mutate=coarse_edges
m mono_e --only=ellis --sector=4,even --mutate=mono_ray
m first_sheet_p --only=planted --mutate=first_sheet
m coarse_p --only=planted --mutate=coarse_edges
m mono_p --only=planted --mutate=mono_ray
m scan_c --only=planted --mutate=scan_c
m empty_pole --only=planted --mutate=empty_pole
m shift_off_p --only=planted --mutate=shift_off
m no_split --only=planted --mutate=no_split
m across_branch --only=sheet --mutate=across_branch
m no_weight --only=sheet --mutate=no_weight
} | tr '\n' '\0' | xargs -0 -P 4 -I{} sh -c '{}'
