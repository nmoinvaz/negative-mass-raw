# I399-win: the order in h of G's settled mass at #387's restart members, at h = 0.02 and 0.0025 (#399)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/399. Code: main b0e25b3 or later
(#267's `settled_mass_member.py`, #284's `settled_mass_restart.py`, #387's `settled_mass_restart_chain.py`, unchanged except the Windows
stubs and the `SETTLED_I267` root), worktree `C:\Users\nathan\Source\negative-mass-i399`. Kit by the coordinator.

## What runs (one lane per h, grid rays only)

| lane | h | steps |
|---|---|---|
| 0 | 0.02 | #284's restart from #267's stored member (`I267-mac`): `base --e=11 --t1=18 --c=0`, `tune --rays=grid`, `read --rays=grid --dp=1` into `runs\h0.02\c0`; #387's `member --arm=grid --t=26` and `--t=38` into `chain\h0.02\grid` |
| 1 | 0.0025 | first #267's `pstar` (to 1e-14) and `member --e=11` into `i267\runs\G_B0.1\h0.0025` (#267's layout, read through `SETTLED_I267`), then the same restart and the two members |

At h = 0.005 on the Mac: the bisection took 75 s (44 runs), the member 30 s, the restart steps 2 to 3 min, a chained member 2 min; h = 0.0025
costs about 8 times that. Cap: 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0; p*_h at h = 0.0025 with hi − lo ≤ 1e-14; the tuned restart pair's fates (−1, +1) at both h; each chained member's
  departure read within 0.05 of its target (#387's reader).
- ORDER (#399's acceptance): with #387's settled masses at h = 0.01 and 0.005 (`I387-mac`) and these at 0.02 and 0.0025, the observed order
  log₂((M_{2h} − M_h)/(M_h − M_{h/2})) at t_dep = 26 and 38 from the finest three h in (1.5, 2.5); or the differences shown to be roundoff
  scatter (below 6.6e-6 at h = 0.005, #253's scatter). The order from the coarsest three is reported beside it.
- The coordinator does the analysis; the runner reports the numbers only.

## Run history

### Launch 1, 2026-11-29 10:05:34 (stopped: lane 1 failed at `member_e11`, the kit's `--pstar`)

Both lanes through WMI `Win32_Process Create` with `conhost.exe --headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File run_lane.ps1 -Lane L`.
Worktree `negative-mass-i399` detached at main b0e25b3; venv python 3.14.10, numba 0.68.1, numpy 2.5.4. Kit 548b5d06, unchanged.

| process | pid |
|---|---|
| lane 0: conhost, powershell (queue), keepawake | 17276, 20676, 2460 |
| lane 1: conhost, powershell (queue), keepawake | 14884, 4480, 22236 |
| memsample | 9716 |

Steps (start, end and wall from `queue_lane<L>.log`; peak GiB is the largest peak working set of the step's python processes in `memlog.csv`, 10 s samples):

| lane | step | start | end | rc | wall | peak GiB | memlog entries |
|---|---|---|---|---|---|---|---|
| 0 | c0_base | 10:05:34 | 10:05:41 | 0 | 0:00:07 | 0.15 | 2 |
| 0 | c0_tune_grid | 10:05:41 | 10:06:02 | 0 | 0:00:21 | 0.13 | 4 |
| 0 | c0_read_grid | 10:06:02 | 10:06:28 | 0 | 0:00:26 | 0.15 | 4 |
| 0 | chain_t26 | 10:06:28 | 10:06:39 | 0 | 0:00:11 | 0.14 | 2 |
| 0 | chain_t38 | 10:06:39 | 10:07:00 | 0 | 0:00:21 | 0.14 | 4 |
| 1 | pstar | 10:05:34 | 10:18:08 | 0 | 0:12:34 | 0.16 | 148 |
| 1 | member_e11 | 10:18:08 | 10:18:09 | 1 | 0:00:01 | n/a | 0 |

Lane 0 (h = 0.02), all rc 0, `lane0_done` = done. Lane 1 (h = 0.0025), `lane1_done` = `failed at member_e11 rc 1`. Nothing of mine runs now.

p*_h at h = 0.0025 (`i267/runs/G_B0.1/h0.0025/pstar/summary.json`): lo 0.01485597835747853, hi 0.014855978357484215, ps 0.014855978357481373,
hi - lo = 5.684688830775997e-15, 44 runs, 752.5 s, stopped null.

Tuned restart pair at h = 0.02 (`logs/h0.02/c0_read_grid.log`, `c0_tune_grid.log`): side -1 at A = 2.144052071344049e-14 ends in collapse (`ev40 collapse`),
side +1 at A = 2.144052072253544e-14 in escape (`e:2.0`); fates (-1, +1). Tune: width 9.094947770248573e-24, 43 runs, `"stopped": null`.

Chained members at h = 0.02, last line of each log, copied:

```
chain_t26: {"h": 0.02, "arm": "grid", "target": 26.0, "delta": 7.001068100204366e-15, "t_dep": 25.986095340720606, "r_th": 1.014074243653815, "g1": 0.047410285787048624, "status": "limit", "plat1": 0.2390757533744508, "secs": 9.7}
chain_t38: {"h": 0.02, "arm": "grid", "target": 38.0, "delta": 8.929586990217677e-21, "t_dep": 38.00189627095973, "r_th": 1.0312904132433844, "g1": 0.046563367612041176, "status": "limit", "plat1": 0.24308439675635785, "secs": 20.6}
```

Memory: free physical memory 15.41 to 21.26 GiB over 74 samples (`memlog.csv`); the sum of peak working sets never exceeded 0.31 GiB.

What went wrong: `member_e11` (lane 1) died after 1 s with `FileNotFoundError` in `settled_mass_b.load_pstar`. The kit passes `--pstar=i267\runs\G_B0.1\h0.0025\pstar`;
`load_pstar(pdir, ...)` opens `<pdir>\G_B0.1\h0.0025\pstar\summary.json`, so `--pstar` has to be the root `i267\runs`. The file it needs exists
at `i267\runs\G_B0.1\h0.0025\pstar\summary.json`. Not fixed here (kit and code unchanged). The `h = 0.0025` base, tune, read and both chain steps have not run;
`corner_of` reads `i267\runs\G_B0.1\h0.0025\e11\member\locus.npz`, which the `member` step writes. The failed step's log is `logs/h0.0025/member_e11.log` and `.log.err`.
A relaunch writes `member_e11.2.log` and leaves these two.
