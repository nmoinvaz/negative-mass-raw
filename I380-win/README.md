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

## Run history

Code: the #297 worktree (`C:\Users\nathan\Source\negative-mass-i297`, `wip/i297-route-order-win`), `settled_mass_route_jobs.py` at 62867aa,
unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. No pilot (the same code and layout ran #297's eight groups).

- **Launch** 2026-11-28 16:07:47 through WMI (`run_lanes.ps1 -NLanes 3`, queue conhost pid 18288; lanes 0, 1, 2 at pids 23600, 21032,
  25084, below normal; `keepawake.ps1`, pid 20076); 18.5 GiB free at launch. Lane L takes the groups of `jobs.txt` with index % 3 == L.
- **Ends**: lane 2 finished 16:41:24 (15 stages), lane 1 at 16:45:58 (15 stages), lane 0 at 16:59:20 (18 stages); `all 3 lanes ended` and
  `lanes_done` at 16:59:20 (51 min 32 s wall); `keep-awake end` at 16:59:49. All 48 stages rc 0; the lanes' `.err` files and every stage's
  `.err` are empty. 18.6 GiB free afterwards; no memory report was needed.
- **Brackets**: every bisection started from `jobs.txt`'s bracket and none failed it; nothing was rerun and nothing was changed.
- **Stage times** (wall, range over the four routes): h = 0.0025: pstar 946 to 1093 s, job 118 to 129 s, member 190 to 205 s; h = 0.005:
  219 to 269 s, 29 to 35 s, 67 to 75 s; h = 0.01: 65 to 69 s, 9 to 10 s, 35 to 41 s; h = 0.02: 20 to 22 s, 3 to 4 s, 26 to 31 s. The
  bisections took 40 to 45 runs (W2 43 to 44, W3 44 to 45, C2 40 to 41, C3 41 to 42; one more run at h = 0.02).
- **Closing check** `route_table.py` (copied unchanged from I297-win; `python -I -X utf8 route_table.py <this folder>`; output in
  `route_table.txt`): per group, the three stages' last rc, the bisection's hi − lo ≤ 1e-14 with no stop, the chain's status `limit`, and the
  pair's ev40_a collapse / ev40_b expand. Result: 16 groups, 48 of 48 stages rc 0, failed checks 0, exit 0; every hi − lo = 5.82e-15, no
  stop, every chain `limit`. It can fail: on this folder `--mutate=rc` (a chain rc of 1), `--mutate=stop` ('static through X') and
  `--mutate=status` ('columns exhausted') each added one FAIL line (on the first group of `jobs.txt`, W2 at h = 0.0025) and exit 1.

## Amendment A1 (coordinator, 2026-11-29, before the orders were read)

The analysis is `settled_mass_route_order.py --set=380` (wip/i297-route-order d2f09b1): #297's RUNS, CTRL (bars unchanged) and PLANT,
and PLAT, the declared plateau test (order from h = 0.01, 0.005, 0.0025 in [1.5, 2.5] at each point). With `--set=297` its output is
#297's record, unchanged. Mutations (certain by construction): ctrl_pt (each point against #283's next point) fails CTRL; runs_tol fails
RUNS; h_swap (the two finest h swapped) makes the orders undefined where the convergence is monotone.
