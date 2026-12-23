# I156-negative-mass-sprite1: stdout of he_accel_d0.py (Hawking-Ellis type on D = 0 of the accelerating bubble)

Machine: sprite1 (Fly sprite, Linux 6.12, 8 cores, 8 GB, slow), `nice -n 10`, OMP_NUM_THREADS=1, at most 4 processes.
Issue: https://github.com/nmoinvaz/negative-mass/issues/156

Design written before any run of record: notes/warp/he_accel_d0.md "Design" and ~/out156/DESIGN.md (2026-12-23 17:13 UTC).
Repository checkout: nmoinvaz/negative-mass main at ac89af8, plus the uncommitted files of the diff.

Files:
- he_accel_d0_output_final.txt: stdout of `python notes/warp/he_accel_d0.py`, run of record (exit 0, 74 s): 20 checks pass, 15 controls fire.
- run1_three_controls_silent.log: the first full run with controls. Exit 1: `disc-sign`, `drop-K1` and `typeIII-drop` were silent. The fix is
  described in the note, "Runs".
- DESIGN.md, REPORT.md, TASK.md: the design as saved before the runs, the run report, and the task as given.
- mac_rerun_output.txt: the coordinator's rerun on the Mac (exit 0; equal to the run of record but for timings).
