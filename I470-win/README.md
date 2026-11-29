# I470-win: G's ET edge to 1e-14 and the mass of the last trapped stretch to d = 1e-13 (#470)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/470. Code: main db4ee7a or later
(`settled_mass_prompt_edge.py edge --tol=`, `settled_mass_prompt_gap.py` reading `PROMPT_GAP_EXTRA`, the Windows stubs), worktree
`C:\Users\nathan\Source\negative-mass-i470`. Kit by the coordinator (`run_lane.ps1`, `keepawake.ps1`; `memsample.ps1` is #444's with the
pattern and the lane count changed).

## What runs (from `notes\wormhole_evolution`, `PROMPT_GAP_EXTRA=I470-win`)

| lane | steps |
|---|---|
| 0 | `pilot_B0.2_h0.005`: `settled_mass_prompt_gap.py read --raw=I470-win\pilot --B=0.2 --h=0.005 --X=30 --As=0.06761884392148655` (one point 1e-11 below #382's bracket; cap 1 h); then B = 0.175 at h = 0.005: `settled_mass_prompt_x60.py fine30 --B=0.175 --h=0.005 --fine=1e-14` (from #382's bracket), `settled_mass_prompt_gap.py read`, `read --fill` |
| 1 | after the pilot: the same three steps at B = 0.2, h = 0.005 |
| 2 | after the pilot: `I395-mac\points\B0.155_h0.01.jsonl` copied to `points\`, then `settled_mass_prompt_edge.py edge --B=0.155 --h=0.01 --tol=1e-14` (resumes #395's bisection from those points), `read`, `read --fill` |

One process per lane, below-normal priority, one thread. Each step's cap is 6 h. On the laptop in #410 an edge bisection at h = 0.005
took about 10 min; #382 measured 4.8 GB peak for an X = 30 point at h = 0.005.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0; the fine brackets at width ≤ 1e-14 with ends ET | not ET (`bisect\X30_B0.175_h0.005_fine.json`,
  `bisect\X30_B0.2_h0.005_fine.json`, `edge\B0.155_h0.01.json`), and the three series in `series\` reaching d ≤ 2e-13.
- The coordinator then applies #396's test unchanged (`I396-mac` README, "The test": S1, LIMIT, POWER, LOG, coverage G3, the same bars)
  to the three series, and #396's h comparison (G5, its bar) at B = 0.175 and 0.2 between these h = 0.005 series and #396's h = 0.01
  ones at d below 1.2e-10. The runner reports the numbers only.

## Run history

(the runner fills this in: launch time and pids, each step's start, end, rc, wall and peak memory, anything unexpected)
