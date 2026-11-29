# I380-win: the order in h of family G's member at #283's route points W2, W3, C2, C3 (D = 4)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), the worktree of #297
(`C:\Users\nathan\Source\negative-mass-i297`, `settled_mass_route_jobs.py` unchanged). Issue:
https://github.com/nmoinvaz/negative-mass/issues/380.

## Method (coordinator, 2026-11-29, before any run here)

- `jobs.txt`: W2 (0.1543, 3, 1), W3 (0.1909, 3, 1), C2 (0.07726, 4, 0.5), C3 (0.09576, 4, 0.5) at h = 0.0025, 0.005, 0.01, 0.02 with
  #283's brackets. At h = 0.02 the bracket's upper end is widened by 1.5, since p*ₕ rises with h (#297 A1). Launch `run_lanes.ps1` and
  `keepawake.ps1` through WMI as I285-win's README does; end marker `lanes_done`.
- The analysis: #297's `settled_mass_route_order.py` with these four points, by the coordinator.

## Criteria (declared now)

- Every bisection hi − lo ≤ 1e-14 with no stop; every chain at its limit.
- Control: the laptop's h = 0.01 and 0.005 members against #283's stored ones, within #297's bars (γ₁ 2e-6, r_th 1e-6, ṙ_th 1e-7).
- The observed order of γ₁, r_th, ṙ_th and the plateau from both triples at each point, reported. The plateau's order from the finest
  triple lies in [1.5, 2.5] at each point, or the order found is reported.
