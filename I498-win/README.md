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

### Tables (copied from `tables.md`, written by `tables498.py`)

Attempt 2 (live, the one that produced the edge records). The scan rows read 0 s because the relaunch skipped their finished groups; the scans' own wall times are the `secs` column below and attempt 1's rows.

#### Attempt 2: steps

| lane | step | start | end | rc | wall | peak GiB (samples) |
|---|---|---|---|---|---|---|
| 0 | scan_lane0 | 2026-11-30T06:47:08 | 2026-11-30T06:47:08 | 0 | 0:00:00 | not sampled (0) |
| 0 | edge_B0.175_h0.0125 | 2026-11-30T06:47:08 | 2026-11-30T06:49:12 | 0 | 0:02:04 | 1.00 (12) |
| 0 | edge_B0.175_h0.02 | 2026-11-30T06:49:12 | 2026-11-30T06:50:04 | 0 | 0:00:52 | 0.47 (5) |
| 1 | scan_lane1 | 2026-11-30T06:47:08 | 2026-11-30T06:47:08 | 0 | 0:00:00 | not sampled (0) |
| 1 | edge_B0.2_h0.0125 | 2026-11-30T06:47:08 | 2026-11-30T06:49:20 | 0 | 0:02:12 | 1.00 (13) |
| 1 | edge_B0.2_h0.02 | 2026-11-30T06:49:20 | 2026-11-30T06:50:13 | 0 | 0:00:53 | 0.47 (5) |

memlog: 18 samples, free memory min 20.04 GiB, max sample gap 11 s

#### Stall scans (from attempt 1, json in `runs/`)

| B | h | hi - lo | p*_h | stopped | secs |
|---|---|---|---|---|---|
| 0.175 | 0.0125 | 5.820760540231618e-13 | 0.0503696000968921 | None | 23.2 |
| 0.2 | 0.0125 | 5.820760540231618e-13 | 0.06821775630611229 | None | 22.0 |
| 0.2 | 0.02 | 5.820760540231618e-13 | 0.06830546671553747 | None | 8.5 |

#### Edge records (`edge/B<B>_h<h>.json`)

| file | e | edge | w_rel | status |
|---|---|---|---|---|
| B0.175_h0.0125.json | -0.004384171962738104 | 0.05014877110837297 | 9.536742993075336e-10 | ok |
| B0.175_h0.02.json | -0.003620133876800824 | 0.050196009963547006 | 9.536743558481971e-10 | ok |
| B0.2_h0.0125.json | -0.008443647503852736 | 0.06764174961835975 | 7.152556583531013e-10 | ok |
| B0.2_h0.02.json | -0.009094213366508397 | 0.06768428222712744 | 7.152557478340989e-10 | ok |


#### p*_h each edge was read against (from the edge records)

| file | p*_h | p*_h source | n_runs | monotone |
|---|---|---|---|---|
| edge\B0.175_h0.0125.json | 0.0503696000968921 | I397-dh610/stallscan_B0.175_h0.0125 | 21 | True |
| edge\B0.175_h0.02.json | 0.050378386467054954 | stallscan_h0.02.json | 21 | True |
| edge\B0.2_h0.0125.json | 0.06821775630611229 | I397-dh610/stallscan_B0.2_h0.0125 | 22 | True |
| edge\B0.2_h0.02.json | 0.06830546671553747 | I397-dh610/stallscan_B0.2_h0.02 | 22 | True |

The `I397-dh610/...` in `ps_src` is the driver's fixed label for the scans under its `--raw` folder (`scan_files`, line 54 of `settled_mass_prompt_edge0025.py`): those three values equal this folder's `runs/stallscan_*` json. B = 0.175, h = 0.02 read `I266-mac/runs/stallscan_h0.02.json`, as the kit says.

#### Attempt 1: steps

| lane | step | start | end | rc | wall | peak GiB (samples) |
|---|---|---|---|---|---|---|
| 0 | scan_lane0 | 2026-11-30T06:44:36 | 2026-11-30T06:45:00 | 0 | 0:00:24 | 0.16 (2) |
| 0 | edge_B0.175_h0.0125 | 2026-11-30T06:45:00 | 2026-11-30T06:45:00 | 1 | 0:00:00 | not sampled (0) |
| 1 | scan_lane1 | 2026-11-30T06:44:36 | 2026-11-30T06:45:08 | 0 | 0:00:32 | 0.16 (3) |
| 1 | edge_B0.2_h0.0125 | 2026-11-30T06:45:08 | 2026-11-30T06:45:09 | 1 | 0:00:01 | not sampled (0) |

memlog: 3 samples, free memory min 21.19 GiB, max sample gap 10 s

Attempt 1's lane files `lane0_done` and `lane1_done` read `failed at edge_B0.175_h0.0125 rc 1` and `failed at edge_B0.2_h0.0125 rc 1`. Attempt 2's both read `done`.

Raw files per edge record: `points/*.jsonl` (one line per point), `runs/B<B>_h<h>/`, `logs/<step>.log` (+ `.err`, all empty in attempt 2), `memlog.csv`, `queue_lane<L>.log`, `queue.log` (keep-awake).
