# I498-win: G's ET edge at B = 0.175 and 0.2 at h = 0.0125 and 0.02, for e(h) at five h (#498)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/498. Code: main 13247bb or later,
unchanged (#286's `settled_mass_b_stall_jobs.py`, #411's `settled_mass_prompt_edge0025.py edge`), worktree
`C:\Users\nathan\Source\negative-mass-i498`. Kit by the coordinator; the coordinator does the analysis.

## What runs

| lane | steps |
|---|---|
| 0 | stall scan B = 0.175, h = 0.0125 (`jobs_lane0.txt`); edges (0.175, 0.0125) and (0.175, 0.02) |
| 1 | stall scans B = 0.2 at h = 0.0125 and 0.02 (`jobs_lane1.txt`); edges (0.2, 0.0125) and (0.2, 0.02) |

p*_h: #266's scan where it exists (I266-mac, h = 0.02, B = 0.175), else this folder's (`runs/stallscan_B<B>_h<h>/`). Edge: `--tol=5e-11`,
as #411. An X = 30 point at h = 0.0125 needs about 1 GB (#470: 5.55 GiB at h = 0.005, scaling as h^-2). Estimate under 1 h per lane; cap 4 h
per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; each new stall scan hi − lo <= 1e-12; each edge status ok with w <= 2e-9.
- MONO: at B = 0.175 and 0.2, e = edge/p*_h − 1 is monotone in h over the five h (0.02, 0.0125, 0.01, 0.005, 0.0025; the last three from
  #382 and #397).
- FIT: e(h) = e0 + c h^p by least squares over the five h: rms residual <= 1e-6 at each B (about 2e-4 of |e|). p and e0 are reported with
  the fit over the four finest h as their spread.
- A planted e(h) = e0 + c h^p with known (e0, c, p) and 1e-8 noise through the same fit recovers p to 0.02 (the coordinator's script, run
  before the reading). Mutation `drop_h`, which drops h = 0.02, changes the fit's p.
The runner reports numbers only.

## Run history

Machine surface-laptop-4 (Windows, 4 cores), two lanes, one thread each, launched through WMI under `conhost.exe --headless`, one `keepawake.ps1`
per lane and one `memsample.ps1`. Tables below are copied from `queue_lane<L>.log`, `memlog.csv`, `runs/stallscan_*/*.json` and `edge/*.json` by
`tables498.py` (`python -I -X utf8 tables498.py [logs/attempt1] > tables.md`); nothing is interpreted.

### Attempt 1: 2026-11-30 06:44:35, code main b8b81bb (logs in `logs/attempt1/`)

- Pids: lane 0 powershell 21208, lane 1 powershell 16088; keepawake powershell 12328 (lane 0) and 21156 (lane 1); memsample powershell 26308.
- Both stall-scan steps ended rc 0 (24 s and 32 s; scans at B = 0.175 h = 0.0125, and B = 0.2 h = 0.0125 and 0.02). Both first edge steps ended rc 1
  within 1 s: `FileNotFoundError: '/proc/meminfo'` at `settled_mass_prompt_edge0025.py` line 77 (`meminfo_gb()`, called by the memory guard because
  `25 * (30 / 0.0125 / 12000)**2` is 1.0000000000000002 > 1.0; at h = 0.02 the guard value is 0.39 and `meminfo_gb()` is not called). Each lane wrote
  `failed at edge_... rc 1` to its `lane*_done`; the h = 0.02 edge steps did not run. Kit and code untouched; reported to the coordinator, who fixed
  `meminfo_gb()` on main at bb90649 (returns `inf` where `/proc/meminfo` is absent).
- Moved to `logs/attempt1/` before the relaunch: `logs/*`, `queue_lane0.log`, `queue_lane1.log`, `queue.log`, `memlog.csv`, `lane0_done`, `lane1_done`.
  `runs/stallscan_*` stays (the relaunched scan steps skip these finished groups).

### Attempt 2: 2026-11-30 06:47:08, code main bb90649 (worktree `negative-mass-i498` detached at bb90649)

- Pids: lane 0 powershell 4140, lane 1 powershell 20708; keepawake powershell 23600 (lane 0) and 7060 (lane 1); memsample powershell 9352.
- Same commands as attempt 1 (`run_lane.ps1 -Lane 0` and `-Lane 1`). Both scan steps skipped their finished groups (rc 0, in the same second) and each lane went to its edges.
