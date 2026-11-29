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
