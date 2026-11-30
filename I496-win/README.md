# I496-win: #365's independent ghost solver on the boxes holding #350's ℓ = 1 zeros and #36's ℓ = 2 pair, D = 4 (#496)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/496. Code: main e9da5fe or later,
unchanged (`notes/wormhole_next/ghost_indep_search.py`, #365), worktree `C:\Users\nathan\Source\negative-mass-i496`. Background: choptuik-large-d's
`hp/data/lowD_states/lowDn_D4.0000_M64.npz` read only (sha256 5f4258062b27…, equal on the Mac and the laptop). Kit by the coordinator; the
coordinator does the analysis.

## What runs

| lane | find | then |
|---|---|---|
| 0 | ℓ = 1, Re −0.8 … 0.1, Im 0.9118 … 1.9 (`D4_l1_box1`) | `k7` on each zero inside (`k7_after_find.py`) |
| 1 | ℓ = 1, Re −3.0 … −1.9, Im −0.9118 … 0.9118 (`D4_l1_box2`) | the same |
| 2 | ℓ = 2, Re −2.0 … −1.2, Im −0.9118 … 0.9118 (`D4_l2_box3`) | the same |

On the Mac #365's ℓ = 2 find in a smaller box took 57 min (322 evaluations); these boxes are larger. Estimate 2 to 8 h per lane; cap 12 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30; #496's acceptance)

- Z1 (box 1): a zero at −0.371265760050 + 1.414697757800 i to 1e-6 with K7 spread ≤ 1e-7, and no zero with a larger real part in the box.
- Z2 (box 2): a zero at −2.398026579562 + 0.445420020347 i to 1e-6 with K7 spread ≤ 1e-7.
- Z3 (box 3): count 0 at kf 63 (agrees with #350), or a zero with K7 spread ≤ 1e-7 (then #350 missed it; reported, not a failure).
- RUNS: every find ends (`ev = done`) with no unresolved cell; every step rc 0.
The targets are #350's table values, so none of this is blind. The runner reports numbers only.
