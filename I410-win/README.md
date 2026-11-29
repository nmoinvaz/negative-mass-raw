# I410-win: where G's ET edge leaves p*ₕ, on #286's 0.001 grid of B (#410)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`. Code: `notes/wormhole_evolution/settled_mass_prompt_edge.py` (#395)
and `settled_mass_b.py` (#266), both unchanged on main (worktree `C:\Users\nathan\Source\negative-mass-i410` at origin/main). Issue:
https://github.com/nmoinvaz/negative-mass/issues/410.

## Method (coordinator, 2026-11-29, before the runs)

- Cells (B, h): h = 0.005 at B = 0.156, 0.157, 0.158, 0.159 (between #395's 0.155 and 0.16); h = 0.01 at B = 0.161, 0.162 (between
  0.16 and #395's 0.1625).
- Each cell, as #395's refinement at B = 0.1625 (`I395-mac/run_refine.sh`):
  1. `settled_mass_b.py stallscan --h=<h> --B=<B> --out=<raw>\stallscan\B<B>_h<h>`: p*ₕ by #266's stall scan, hi − lo ≤ 1e-12;
  2. `settled_mass_prompt_edge.py edge --raw=<raw> --B=<B> --h=<h>`: the ladder below p*ₕ, the bracket and the bisection of the ET
     edge to 1e-10 (the driver reads p*ₕ from this folder's `stallscan\`);
  3. `gain --center=ps`, `gain --center=edge`, `second --center=edge`.
- Lanes (`run_lane.ps1 -Lane L`, one process each, below-normal priority): 0 = h 0.005, B 0.156, 0.157; 1 = h 0.005, B 0.158, 0.159;
  2 = h 0.01, B 0.161, 0.162. Peak memory per process about 4.8 GB at h = 0.005 and 1.7 GB at h = 0.01 (#382's X = 30 points), so about
  11 GB for the three. A failed step stops its lane (rc ≠ 0), which is the stop condition. No pilot: the commands and the code are #395's,
  run there at B = 0.1625 at both h.

## Criteria (declared now; the analysis is the coordinator's)

- RUNS: every stall scan hi − lo ≤ 1e-12 with no stop; every edge status ok with bracket width ≤ 2e-9 · p*ₕ; the gains and the second-run
  starts read.
- #410's acceptance, read with `settled_mass_prompt_edge.py table` and `report` over this folder together with #395's cells: at each h,
  the B interval of width 0.001 in which the edge first leaves p*ₕ by more than 2 × its bracket width (e < −2w), against #286's last stall
  B at that h (0.160 at h = 0.01, 0.156 at h = 0.005, `I286-win`). They coincide (the same interval, or the edge leaves within 0.001 of
  the stall end), or the offset is reported. The gains at p*ₕ classify each cell stall or prompt by #286's bands; a cell whose gain class
  and edge disagree (stall with the edge detached, or prompt with it at p*ₕ) is reported by name.

## Amendment A1 (coordinator, 2026-11-29, after attempt 1)

Attempt 1 stopped at each lane's first edge step: `ModuleNotFoundError: No module named 'resource'` (the reader's peak-memory call,
POSIX only). The three first stall scans finished (rc 0, hi − lo 5.8e-13) and are kept. Fix on main 68a321d:
`settled_mass_prompt_edge.py` installs #285's Windows stub (`settled_mass_b_x40.win_resource`, as `settled_mass_prompt_wide.py` does)
before a run. `run_lane.ps1` now skips a stall scan whose `stallscan_h<h>.json` exists. Nothing else changes; the criteria stand.
