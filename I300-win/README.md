# I300-win: the roundoff floor of the D = 5 settled mass at half #246's finest h (#300, the D = 5 part)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), worktree `C:\Users\nathan\Source\negative-mass-i300`
on `wip/i300-d5-finer` (e951a6b; script by the coordinator). Issue: https://github.com/nmoinvaz/negative-mass/issues/300. D = 6 at the
finer h needs about 37 GB per run and is not here.

## Method (coordinator, 2026-11-29, before any run here)

- `settled_mass_d56_fine.py lanes`, one lane per family (`jobs.txt`: "3 S", "3 G"):
  - it bisects p*ₕ at h = h(k=2)/2 = 0.000883883 (k = 3) to hi − lo ≤ 1e-14 with #40's bisection, inside p*(k=2) ∓ 4|p*(k=1) − p*(k=2)|
    read from #246's raw;
  - then it runs #246's `job` unchanged at δ = 1e-8, K = 28, without noise and with #246's ulp-noise realizations (u, seed) = (1, 1),
    (1, 2), (1, 3), (64, 1), (2²⁰, 1), into #246's layout `runs/D5_<fam>_k3_d1e-8[_rn_u<u>_s<seed>]`.
  - On Windows `resource` comes from the peak working set.
- Launch `run_lanes.ps1` (two lanes) and `keepawake.ps1` through WMI as I285-win's README does; end marker `lanes_done`.
- Mac pilot, S: the bisection 27 min, hi − lo 6.3e-15, no stop, p*ₕ = 4.505e-6 (k = 2: 1.802e-5, a factor 4.0, S's p*ₕ being
  truncation); the job 7 min, 4.8 GB peak, status `limit`, M_end 0.145864 (#246 at k = 2: plateau 0.145859). On the laptop expect
  about 3 h per lane and about 10 GB for both lanes.

## Criteria (declared now; the analysis is the coordinator's)

- Every bisection hi − lo ≤ 1e-14 with no stop; every chain status `limit`.
- The issue's test, #246's rule: per family, R = max over the three windows of |M_noisy − M| (the u = 1, 64 realizations against the
  noise-free run) over E = |M(k=2) − M(k=3)| (the plateau over the last 1.0 of x⁺; #246's k = 2 run of record). R ≥ 1 "reached",
  0.1 to 1 "approached", < 0.1 "not reached". The issue asks for R ≥ 1 and the order in h there; if it is not reached at k = 3, that is
  reported.
- RNR as #246: the 2²⁰ dose moves M by at least 10 times the 2⁻⁵² scatter.
- The order in h of the plateau from k = 1, 2, 3, reported.

## Run history

Code: the i300 worktree (`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer-win`) at e951a6b for the run (pulled to 2d294e0 at
18:37, which only added files), `settled_mass_d56_fine.py` unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. No pilot here (the smoke
test of the imports and the `resource` stub passed). `memsample.ps1` is mine: every 30 s it appends the free memory and the run's python
processes' working sets and peaks to `memlog.csv`, and only reports.

- **Launch** 2026-11-28 18:17:19 through WMI with `conhost.exe --headless` (`run_lanes.ps1`, conhost pid 21708; lanes 0 and 1 at
  pids 20372 and 24004, below normal; `keepawake.ps1`, conhost pid 7196; `memsample.ps1`, conhost pid 24116); 20.5 GiB free at launch
  (31.8 GiB in all). Lane 0 is S, lane 1 is G.
- **Ends**: lane 0 finished 20:11:34, lane 1 at 20:44:31; `all 2 lanes ended` and `lanes_done` at 20:44:31 (2 h 27 min 11 s wall);
  `keep-awake end` at 20:44:53. All 14 stages rc 0 (2 bisections, 12 jobs); the lanes' `.err` files and every stage's `.err` are empty.
  23.2 GiB free afterwards. #287's and #299's `run.ps1` ran 18:37 to 18:46 beside these lanes (while the lanes were in their bisections).
- **Bisections** (h = 0.000883883, k = 3): S: bracket p*(k=2) ∓ 2.163e-4, p*ₕ = 4.505119714866884e-06, hi − lo = 6.30e-15, no stop, 3129 s;
  G: bracket ∓ 4.137e-4, p*ₕ = 0.010689826970990524, hi − lo = 6.02e-15, no stop, 5016 s.
- **Jobs** (δ = 1e-8, K = 28; wall time from the lane log; peak memory is `maxrss_MB` in each `summary.json`, the process's peak working
  set through the Windows stub; every status `limit`):

  | family | noise (u, seed) | rc | wall | peak working set | F_end | M_end |
  |---|---|---|---|---|---|---|
  | S | none | 0 | 612 s | 11 529 MB | 4.0232e+08 | 0.14586449717698233 |
  | S | (1, 1) | 0 | 612 s | 11 530 MB | 4.0244e+08 | 0.14586422656420275 |
  | S | (1, 2) | 0 | 617 s | 11 529 MB | 4.0238e+08 | 0.1458642329604427 |
  | S | (1, 3) | 0 | 634 s | 11 530 MB | 4.0241e+08 | 0.145864514657564 |
  | S | (64, 1) | 0 | 629 s | 11 530 MB | 4.0242e+08 | 0.14586437563928153 |
  | S | (2²⁰, 1) | 0 | 621 s | 11 531 MB | 4.0217e+08 | 0.14605402475361282 |
  | G | none | 0 | 745 s | 13 792 MB | 4.0217e+08 | 0.2639436430098173 |
  | G | (1, 1) | 0 | 727 s | 15 958 MB | 4.0214e+08 | 0.26394398634391036 |
  | G | (1, 2) | 0 | 649 s | 17 126 MB | 4.0213e+08 | 0.26394405218084044 |
  | G | (1, 3) | 0 | 554 s | 17 126 MB | 4.0229e+08 | 0.26394229583814993 |
  | G | (64, 1) | 0 | 574 s | 17 127 MB | 4.0217e+08 | 0.2639437356215546 |
  | G | (2²⁰, 1) | 0 | 567 s | 17 132 MB | 4.0172e+08 | 0.264000931466918 |

- **Memory** (`memlog.csv`, 293 samples from 18:17:20 to 20:44:09): the README's estimate was about 10 GB for both lanes (the Mac's S job
  peaked at 4.8 GB). Here the S job peaks at 11.5 GB and the G job at 13.8 to 17.1 GB. The sum of the run's working sets reached 22.47 GiB
  (19:59:55) and the sum of the processes' peaks 26.89 GiB (20:00:56), while both big jobs ran (28 samples). Free memory fell to 3.09 GiB at
  19:46:21 and to 0.05 GiB at 19:59:55; 4 samples lie below 1 GiB (19:47:21 to 20:00:26) and 6 below 3 GiB. The S job's working set dropped
  to 1.9 GiB at about 19:48 (Windows trimmed it), and no stage failed. The G jobs took 554 to 574 s after the S lane finished at 20:11:34 and
  727 to 745 s while it ran. Nothing was stopped, reniced or changed because of memory; the harness stopped my first `lanes_done` wait
  shell under the pressure, and the second wait loop, started at the coordinator's request, saw `lanes_done`.
