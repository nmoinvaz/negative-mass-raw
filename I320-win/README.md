# I320-win: G's settled mass on the route (5.0, 1.0), with (M − P4)/ṙ_th declared first (#320)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), the worktree of #297
(`C:\Users\nathan\Source\negative-mass-i297`, `settled_mass_route_jobs.py` unchanged). Issue:
https://github.com/nmoinvaz/negative-mass/issues/320. D = 4, family G, δ = 1e-8.

## Method (coordinator, 2026-11-29, before any run)

- The route is the stored candidate (x_c, w) = (5.0, 1.0) of #313's tunings (`I313-mac/dev/devselect.1.log`): B = 0.05128, 0.09842,
  0.1202, with γ₁ 0.01197, 0.04783, 0.07492, ṙ_th −8.77e-4, −2.03e-3, −1.56e-3 and leverage 0.173, 1.189, 1.854 in #295's design at the
  development h. Brackets: `settled_mass_route.py bracket` at h = 0.02 on the Mac gave (0.0002, 0.0004), (0.0008, 0.0016),
  (0.0008, 0.0016); the lower ends are divided by 1.25, since p*ₕ falls by a few percent at finer h (#297, #380).
- `jobs.txt`: the three members at h = 0.005 and 0.01. Launch `run_lanes.ps1` and `keepawake.ps1` through WMI as I285-win's README
  does; end marker `lanes_done`.

## Declared before any run (the issue's test; the analysis is the coordinator's)

- **The range.** At h = 0.005, every new point's (M − P4)/ṙ_th lies in [−0.085, −0.040], where M is the plateau, P4 is #295's frozen
  fit (M₀ = 0.223086, (a, b, c) = (0.2296318924, 0.2834170383, 0.7657657062)) and γ₁, r_th, ṙ_th are #266's and #267's readings at
  ε = 1e-3. Otherwise the values are reported. On #305's route it is −0.080, and on #313's −0.045.
- **Reported beside it:** M − P4, and FITQ, the rms of the static-member fit at departure, interpolated from the member's rows
  (bar 1e-4, as #267).
- **The member at two h:** γ₁, r_th and ṙ_th at h = 0.01 against 0.005, reported.
- **Runs:** every bisection hi − lo ≤ 1e-14 with no stop; every chain at its limit.
- **Not done here:** SEP, #283's separation test against family B.

## Run history

Code: the #297 worktree (`C:\Users\nathan\Source\negative-mass-i297`, `wip/i297-route-order-win`), `settled_mass_route_jobs.py` at 62867aa,
unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. No pilot (the same code and layout ran #297's and #380's groups).

- **Launch** 2026-11-28 17:19:24 through WMI (`run_lanes.ps1 -NLanes 3`, queue conhost pid 21424; lanes 0, 1, 2 at pids 18712, 17088,
  5744, below normal; `keepawake.ps1`, pid 26596); 20.5 GiB free at launch. Lane L takes the groups of `jobs.txt` with index % 3 == L,
  so each lane ran one member at h = 0.005 then h = 0.01.
- **Ends**: lane 0 finished 17:27:04, lane 1 at 17:27:23, lane 2 at 17:27:24 (6 stages each); `all 3 lanes ended` and `lanes_done` at
  17:27:24 (8 min 0 s wall, not the 30 min estimated); `keep-awake end` at 17:27:25. All 18 stages rc 0; the lanes' `.err` files and every
  stage's `.err` are empty. 18.6 GiB free afterwards; no memory report was needed.
- **Brackets**: every bisection started from `jobs.txt`'s bracket and none failed it; nothing was rerun and nothing was changed.
- **Stage times** (wall, range over the three members): h = 0.005: pstar 239 to 254 s, job 33 s, member 73 to 76 s; h = 0.01: pstar 64 to
  69 s, job 10 s, member 39 to 42 s. The bisections took 37 runs (B = 0.05128) and 39 runs (B = 0.09842, 0.1202).
- **Closing check** `route_table.py` (copied unchanged from I380-win, which is I297-win's; `python -I -X utf8 route_table.py <this
  folder>`; output in `route_table.txt`): per group, the three stages' last rc, the bisection's hi − lo ≤ 1e-14 with no stop, the chain's
  status `limit`, and the pair's ev40_a collapse / ev40_b expand. Result: 6 groups, 18 of 18 stages rc 0, failed checks 0, exit 0; every
  hi − lo = 6.98e-15, no stop, every chain `limit`. It can fail: on this folder `--mutate=rc` (a chain rc of 1), `--mutate=stop`
  ('static through X') and `--mutate=status` ('columns exhausted') each added one FAIL line (on the first group of `jobs.txt`,
  B = 0.05128 at h = 0.005) and exit 1.

## Amendment A1 (coordinator, 2026-11-29): the analysis, written and dry-run before the results were read

`settled_mass_route_speed.py` (wip/i320-route-speed 72e29f4): RUNS and RANGE as declared, with M − P4, FITQ and the member at two h
reported. Dry folder: #283's W1, W2, W3 standing in for the three members (`coordinator_dry/`); RANGE fails there, as stand-ins on
another route may. Mutations: runs_tol fails RUNS; range_up (the range moved to [−0.035, 0.010]) fails RANGE if the values lie in the
declared range. SEP is not computed (declared above).
