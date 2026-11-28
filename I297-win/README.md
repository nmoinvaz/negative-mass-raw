# I297-win: the order in h of family G's member at #283's small-γ₁ route points W1 and C1 (D = 4)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), worktree `C:\Users\nathan\Source\negative-mass-i297`
on `wip/i297-route-order` (62867aa; scripts by the coordinator). Issue: https://github.com/nmoinvaz/negative-mass/issues/297.

## Method (coordinator, 2026-11-29, before any run here)

- `settled_mass_route_jobs.py` runs #283's `settled_mass_route.py` pstar, job and member unchanged, per group "B XC W H LO HI"
  (#283's jobs format), into `runs/R_B<B>_xc<XC>_w<W>/h<H>/`, with the Windows `resource` stub of #286's wrapper.
- Mac pilot: W1 (0.07905, 3, 1) at h = 0.01 reproduces #283's stored p*ₕ (lo, hi), chain and member bit for bit (50 s).
- `jobs.txt`: W1 = (0.07905, 3.0, 1.0) and C1 = (0.0393, 4.0, 0.5) at h = 0.0025, 0.005, 0.01, 0.02, with #283's brackets; the
  finest first. Launch `run_lanes.ps1` and `keepawake.ps1` through WMI as I285-win's README does; end marker `lanes_done`.

## Criteria (declared now; the analysis is the coordinator's)

- Every bisection hi − lo ≤ 1e-14 and no stop; every chain ends with status `limit`.
- Control: the laptop's h = 0.005 and 0.01 members against #283's stored ones (Mac): γ₁ within 2e-6, r_th within 1e-6, ṙ_th within
  1e-7 (the machines differ at roundoff, I285-win A1).
- The issue's test: from the four h (on this laptop), the observed order of γ₁ at W1 from (0.01, 0.005, 0.0025) lies in [1.5, 2.5], or
  the order found is reported; the same for r_th and ṙ_th, and for C1. The Richardson values of γ₁, r_th, ṙ_th (from the finest two
  h, observed order) are stated, and #283's P3 is recomputed with them.
