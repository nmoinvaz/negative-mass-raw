# I397-dh610: G's ET edge at h = 0.0025, its detachment at B = 0.155 to 0.158 (#411) and its h dependence at B = 0.175 and 0.2 (#397)

Machine: dh610-fedora (Fedora, i7-12700, 20 threads and 62 GB shared with choptuik-large-d), runner `negative-mass-dh610-i397-me` (claude-me).
Issues: https://github.com/nmoinvaz/negative-mass/issues/411 and https://github.com/nmoinvaz/negative-mass/issues/397
Code: branch `wip/i397-edge0025` of nmoinvaz/negative-mass (from origin/main 4847837), worktree `~/Source/negative-mass-i397`,
`notes/wormhole_evolution/settled_mass_prompt_edge0025.py` (imports #395's `settled_mass_prompt_edge.py` and #410's `settled_mass_prompt_edge_grid.py` unchanged).
Python `~/Source/negative-mass-venv314/bin/python`, `NUMBA_NUM_THREADS=1`, long jobs as transient units `nm-i397-<name>` (Nice=10).

## Questions

- #411: at h = 0.0025, does the ET edge of family G (D = 4, X = 30) leave p*_h in #286's finest-h stall-end interval, B between 0.156 and 0.157?
- #397: at B = 0.175 and 0.2, is there an ET edge below p*_h at h = 0.0025, and does it converge in h (|e(0.0025) - e(0.005)| < |e(0.005) - e(0.01)|, e from #382)?

## Definitions (fixed here)

- Edge, ladder, bracket, bisection, e = edge/p*_h - 1 and w = bracket width / p*_h are #395's (`settled_mass_prompt_edge.py edge`, unchanged). The gains and their classes are #286's
  (`gain --center=ps`, unchanged): stall when both gains T(p*_h -/+ 1e-8) - T(p*_h -/+ 1e-6) are >= 2.0, prompt when both are below.
- **p*_h at h = 0.0025**: B = 0.155, 0.156, 0.157, 0.158 from #286's stall scans (`I286-win/runs/stallscan_B<B>_h0.0025/`, bisected to hi - lo = 5.8e-13, not rebisected). B = 0.175 and 0.2
  from #286's code run here (`settled_mass_b_stall_jobs.py`, one group per B, the same `settled_mass_b.py stallscan`), into `runs/stallscan_B<B>_h0.0025/`.
- **Edge bisection tolerance 5e-11 in A** (`edge --tol=5e-11`; #395 used 1e-10). Declared before any record: from the two reference points (p*_h -/+ 1e-8, 2e-8 apart) eight halvings
  end at 7.81e-11, which is 2.01e-9 of p*_h = 0.0388, above the RUNS bar of 2e-9 (the failure #410 reported at B = 0.156, h = 0.005). At 5e-11 the width is <= 5e-11, w <= 1.3e-9 for p*_h >= 0.0383.
- **Memory guard**: an evolution at h = 0.0025 starts only when MemAvailable >= 25 GB; two processes at most. It only waits; nothing is stopped or killed over memory. A watcher (`memsample.sh`,
  every 30 s) only reports.

## Pilot (cost only; declared before it ran)

One X = 30 point at h = 0.0025, B = 0.156, A = p*_h (1 - 1e-6) (the ladder's first rung), into `pilot/` (not into `points/`), under `/usr/bin/time -v`, stop condition 3 h. It is run before the
checks below are written because its purpose is its wall time and peak memory for the plan on #411. Its label is printed and read but no bar depends on it; the lane's first rung at B = 0.156
runs the same A again, and the two records must agree (PIL1 below).
