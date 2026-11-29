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


### Launch

Launched 2026-11-29 06:50:48 (local) through WMI (`Win32_Process.Create`, `conhost.exe --headless powershell ... run_lane.ps1 -Lane L`),
one `keepawake.ps1` per lane and `memsample.ps1`. Worktree at main db4ee7a (detached). Free memory at launch 21.6 GiB.

| lane | conhost pid | lane powershell pid | keepawake pid |
|---|---|---|---|
| 0 | 26192 | 23280 | 23560 |
| 1 | 8768 | 25160 | 20888 |
| 2 | 24624 | 3556 | 16832 |

`memsample.ps1` pid 15464. Pilot started 06:50:49 (python pid 4144, the launcher; the worker is its child).

### Steps

All ten steps rc 0, none stopped at its cap. Lanes 1 and 2 were launched with lane 0 and waited for `pilot_done`, which read
`ok` from 06:51:13. Last lane ended 07:13:32; all three keep-awakes ended by 07:13:50, `memsample.ps1` stopped on its own. Nothing of mine runs.
Wall time of the run 22 min 43 s (06:50:49 to 07:13:32); the README estimated 3 to 8 h.

| lane | step | start | end | rc | wall | peak (GiB, `memlog.csv`) |
|---|---|---|---|---|---|---|
| 0 | pilot_B0.2_h0.005 | 06:50:49 | 06:51:13 | 0 | 24 s | 5.55 |
| 0 | fine30_B0.175_h0.005 | 06:51:14 | 06:56:18 | 0 | 5 min 04 s | 5.55 |
| 0 | read_B0.175_h0.005 | 06:56:18 | 07:13:32 | 0 | 17 min 14 s | 5.53 |
| 0 | fill_B0.175_h0.005 | 07:13:32 | 07:13:32 | 0 | under 1 s (0 new points) | no sample |
| 1 | fine30_B0.2_h0.005 | 06:51:19 | 06:56:29 | 0 | 5 min 10 s | 5.55 |
| 1 | read_B0.2_h0.005 | 06:56:29 | 07:09:52 | 0 | 13 min 23 s | 5.53 |
| 1 | fill_B0.2_h0.005 | 07:09:52 | 07:10:15 | 0 | 23 s (1 new point) | 5.53 |
| 2 | edge_B0.155_h0.01 | 06:51:20 | 06:52:40 | 0 | 1 min 20 s | 1.49 |
| 2 | read_B0.155_h0.01 | 06:52:40 | 06:55:18 | 0 | 2 min 38 s | 1.48 |
| 2 | fill_B0.155_h0.01 | 06:55:18 | 06:55:25 | 0 | 7 s (1 new point) | no sample (log 1.48) |

Peak = the largest peak working set in `memlog.csv` of the step's python worker (the child of the pid in `queue_lane<L>.log`; 10 s samples).
The step logs' own largest `peak N MB` agree (5.55 and 5.53 GiB at h = 0.005, 1.48 GiB at h = 0.01; the `edge` log prints none).
Whole run: 134 samples, 06:50:51 to 07:13:23; free memory 11.90 to 21.79 GiB; sum of the working sets at most 9.61 GiB (three workers).
Table made by `steps470.py` (scratch script, reads `queue_lane*.log`, `memlog.csv` and `logs\`).

### Fine brackets (copied from the logs and the stored JSON)

| point | width | ends | runs |
|---|---|---|---|
| B 0.175, h 0.005, X 30 (`bisect\X30_B0.175_h0.005_fine.json`) | 7.327e-15 | ET at A 0.05012333005126801 (`bise_fine_012`) \| RC at A 0.050123330051260684 (`bise_fine_013`) | 13 (all new) |
| B 0.2, h 0.005, X 30 (`bisect\X30_B0.2_h0.005_fine.json`) | 9.936e-15 | ET at A 0.06761884399370557 (`bise_fine_013`) \| RC at A 0.06761884399369564 (`bise_fine_012`) | 13 (all new) |
| B 0.155, h 0.01, X 30 (`edge\B0.155_h0.01.json`) | 9.53e-15 | ET at A 0.038270864418767966 \| RC at A 0.03827086441875843 | `n_runs` 21 (resumed from #395's points); e = -3.114953e-12 (ET end -2.990386e-12, non-ET end -3.239520e-12); ladder monotone True; `status` ok |

Edge printed by the read logs: 0.05012333005126435 (B 0.175), 0.0676188439937006 (B 0.2), 0.0382708644187632 (B 0.155).

### Series (`series\`)

| series | rows | reads in the `read` log, then `fill` | smallest d in the series (and in the logs) |
|---|---|---|---|
| `X30_B0.175_h0.005.jsonl` | 59 | 59, then 0 | 4.032885136950881e-14 |
| `X30_B0.2_h0.005.jsonl` | 46 | 45, then 1 (at d 4.294e-10) | 2.4841240175987878e-14 |
| `X30_B0.155_h0.01.jsonl` | 31 | 30, then 1 (at d 3.711e-08) | 3.3383018571697676e-14 |

The last point of each `read` log: B 0.175 `bise_fine_009` d 9.899719932704443e-14; B 0.2 `bise_fine_009` d 6.458722445756848e-14; B 0.155
`bise_017` d 3.3383018571697676e-14 (the logs list the reads in file order, so the smallest d is not always the last).

### Unexpected

- The run took 23 min, not 3 to 8 h: the pilot 24 s (cap 1 h), one point 20 to 25 s at h = 0.005 on one thread, 6 s at h = 0.01.
- Nothing failed, no stderr file holds text (`logs\*.err` all empty), no step was stopped, no memory event.
- `fill_B0.175_h0.005` found 0 new points and ended at once.
- The analysis (#396's test and its h comparison) is the coordinator's and is not done here.
