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
