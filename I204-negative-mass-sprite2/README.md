# I204-negative-mass-sprite2: #183's floor and small-η* points walked below η = 10⁻⁶

Machine sprite2 (Fly sprite, 8 cores shared, no GitHub credentials). Issue https://github.com/nmoinvaz/negative-mass/issues/204.
Worktree `~/w204` (negative-mass main at 9bd16fe plus the uncommitted changes of this task). At most 4 processes, `nice -n 10`,
`OMP_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`. Rust 1.99.1 (the crate's lock: multishoot 5.0.0, multisolver 0.3.0, multidouble 6.1.0),
`~/venv/bin/python` (sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1). Inputs: negative-mass-raw `I183-rpi5/dump_run_04a`
(read in a sparse clone at ~/raw204/r) and `conical_cstar.py` (#205, read-only).

The design (points, lanes, the inner-crossing rule, the planted cases, the checks with their pass rules, each mutation with its declared
effect) is section D of "Below η = 10⁻⁶ (#204)" in `notes/warp/conical_offgrid.md`. `DESIGN_first.md` is the text saved at 17:48 UTC on
2026-12-25 and `DESIGN.md` the text with amendment A1 saved at 17:57, both before the first stage of the run of record (17:59). Amendment A2
(declared effects of `eq-coeff`, `locator-side`, `plant-shift`) is in the note only: written after stage a started, before any control ran.
(The README was written before the run; the list of contents below was completed after it.)

## Contents

- `run_{a,b,c,d,e,f,g,h}.log|.rc|.time`: stdout, exit code and time of each stage of the run of record (a: gating checks; b: S23 and S4 and the ladder;
  c: S188; d: extensions; e: ladder on S188; f: the 13 undecided points to 1e-30; g: double- against quad-double; h: gating checks rerun with the final binary);
  `run_a2`, `run_b2`: stages a and b rerun with the script of that moment (equal to a and b, times apart).
- `ctl/`: the control logs (`ctl_<name>.log|.rc`); `ctl_p1|p2|p3.log|.rc|.time` are the three control processes. `ctl/ctl_eq-coeff_first_EXTRA_notes_a.*` is the first
  `eq-coeff` run, which failed `notes_a` by a script defect (fixed, rerun in p3).
- `dump_<stage>/`: every `offgrid` record of the stage (the command line, then the JSON lines).
- `sys/`: `run_record.sh`, `run_controls.sh`, `assemble_output.py` (builds `conical_offgrid_i204_output.txt`), the binary and script hashes.
- `work/`: helper scripts of the development runs (`og.py`, `select27.py`, `cstar_map.py`, `pilot1.py`, `scan_inputs.py`), the saved development logs
  (`dev_00_od_pilot.log`, `dev_01_lanes_halving_map.log`; the other pilots were printed and not saved, D0), and the default-path checks
  `bit_for_bit.py` (+ `.log`, `bit_for_bit_final.log`), `regress_default.py`, `diffkeys.py` (+ `diffkeys_new.log`, `diffkeys_headcrate.log`).
