# I551-rpi5: why #518's planted continuation misses C3 (step 1), then c03 near alpha_0 = 1.18 under a root-based rule (step 2)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one BLAS thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/551 (follows #518, merged 7f18e60; F212).
Code: `phase2/nonradial/compact_polar_touch551.py` on branch `wip/i551-c3-touch` (worktree `~/Source/negative-mass-i551`, base 3e0740d). It imports #6's `polar_solver`,
`compact_polar_follow518*.py` and the #512 to #550 scripts unchanged. Everything below is **numerical evidence** from #6's determinant D unless a line says otherwise.

Layout: `scripts/` (`launch_I551.sh`, a flock'd two-slot queue over `lists/*.txt` lines `name|command`), `logs/` (every log is kept; a finished job appends `<name> exit N`), `done/*.rc`,
`runs/` (jsons of record), `dev/` (development runs, not of record), `stars551/` (#518's stars copied, `SHA256SUMS_from_I518.txt`), `cache/`.
Inputs read from `../I518-rpi5/` (read-only): `runs/p4a.json`, `runs/c3diag.json`, `runs/track_c03_down.json`, the stored attempts and 16-point rings of #518.

## Declaration, part 1: step 1 (written after the development looks listed below and before any run of record)

### The task

C3 is the bar on the stage-1 phase-fit rms of #518's compass (0.2 deg). The planted continuations P4a and P4b missed it (0.3925 and 0.3206 deg), at their 1.25 attempts only. #518 refuted integrator
noise (X2: rtol 1e-10 against 1e-12 gives the same phase to 0.0000 deg) and curvature (X4: an order-2 polynomial in arg h leaves 0.26 deg of 0.35). Step 1 states a cause, shows a change that moves
the phase rms of the failing attempts below the bar, and shows a mutation that brings the miss back. It also answers whether C3 bears on the class of a root. Planted data only, except the last
(bearing) part, which runs #6's root finder on real c03 stars.

### Development looks (before this declaration; they produced the hypothesis, they are not the test)

1. Stored #518 attempts (no D call): stage-1 rms against ring radius `r` and the lowest Re s on the rings.
   - Planted, first 1.25 attempt (P4a and P4b alike): ring centre Re s -9.45e-3, `r` 1e-3, rms 0.3206 deg. Refined 1.25 attempt: Re s -8.92e-3, `r` 7.5e-4, rms 0.3925 deg. The passing 1.2875 attempt:
     Re s +2.3e-4, `r` 1e-3, rms 0.0074 deg; the 1.2750 attempts at Re s -1.4e-3 pass too (0.0073, 0.0007 deg). All ring points of the failing attempts have Re s < 0.
   - Real tracks: rms / r^2 is nearly constant along a track (c03 up 9.4e3 to 1.2e4 deg per unit^2; upper zero 6e3 to 8e3; c03 down 1.2e4 rising to 6.7e4 at 1.15). The planted failure is 3.2e5 (40 times
     the passing planted attempt). Real C3 misses (r 2e-3 to 6e-3) look like the second Taylor term of the order-1 model; the planted one does not.
2. `polar_solver.zerilli_q` integrates the Riccati equation for q = f Z'/Z inward along the real axis from `r_start = r_m + 40/|s| + 20 l/|s| + 50`. The decaying solution is the one
   subdominant inward only for Re s > 0. For Re s < 0 a start error grows like exp(-2 Re s Dr), Dr about 960 at Im s = 0.109. `r_start` and the start branch depend on |s|, which is not analytic.
3. Probe of `q` at 4 of the 16 stored points of each planted attempt (1.25: Re s -8.6e-3 to -1.03e-2; 1.2875), start moved to `r_m` + 50 ... 3000: at 1.25 the production `q` has `Re(q/s) > 0`
   (the other branch, not q ~ -s) and differs from the converged value by 7e-3 (absolute, |q| about 0.09); at 1.2875 it agrees to 5e-8. Per-point numbers are in `dev/`.

4. `qtable` once as a development run (`dev/qtable_dev.log`, 8 s, after the script was written and before any run of record; it printed Q0, Q1, Q2 all PASS, no bar changed). It shows what the
   bars did not state: production `q` differs from `q_ref` by 4.5e-6 (1.25 star, Im s 0.109) and 2.1e-6 (1.175 star, Im s 0.4857) already at Re s = 0, where the real-axis start error does not
   contract. Its size is measured, not asserted; B1 tests whether it moves a root. The branch of production `q` flips (Re(q/s) > 0) between Re s -6e-3 and -8e-3 at the 1.25 star.

### Hypothesis (the cause under test)

**H_ric.** At Re s well below 0 the production exterior Riccati integration leaves the decaying branch, so D is not the analytic continuation of D from Re s > 0 and its phase on a ring is rough. The
decaying Zerilli solution for Re s < 0 is reached by continuing the integration path: integrate along `r = r_m + t u`, `u = conj(s)/|s|`, where s u = |s| > 0 and the inward integration contracts
like exp(-2|s|(T - t)). The ray from `r_m` has no singularity of V between it and the real axis (poles of V at r = 0, 2M, -3M/lambda lie to the left of `r_m`).

Prediction (quantitative, before running): replacing `q` by the ray value `q_ref` and nothing else leaves D unchanged where Re s >= -1e-3 and removes the rough phase at the failing rings, so the
order-1 rms falls from 0.32 and 0.39 deg to about the passing attempt's level (0.01 deg), below the 0.2 deg bar; restoring the real axis brings it back.

Alternatives not separately tested: the |s|-dependent chunk count of `_integrate_plane` and the |Re k|-dependent `Rs` of `scalar_plane`. H_ric is tested for sufficiency (changing `q` alone
fixes the phase); if a residual stays, it is reported as such. Real-track misses are not a hypothesis here: they are reported as the r^2 scaling above (a table, `runs/c3x_real.txt`, no check).

### Definitions

- `q_prod`: `P.zerilli_q(s)` unchanged. `q_ref(s, T, u)`: the same Riccati equation in `t` along `r = r_m + t u` (`dq/dt = u (s^2 + V(r) - q^2) / f(r)`), the same start rule (`-sqrt(s^2 + V)` with the branch
  `Re(q0/s) < 0`) at `t = T`, T = `40/|s| + 20 l/|s| + 50` unless stated, DOP853 rtol 1e-11 atol 1e-14 (the production's), `u = conj(s)/|s|`. Shared with production: V, the ODE, the start rule, the solver.
- The patched D replaces `P.zerilli_q` by `q_ref` on the instance (`P.zerilli_q = ...`); nothing else changes (#6's file is not edited).
- Rings as #518's `locate` stage 1: centre `z0` (the stored stage-0 estimate), radii `r` and `r/10` (`r` the stored stage-1 radius), 8 points each at angles `0.1 + 0.37 + 2 pi j / 8`, rtol 1e-10 (the record's);
  the planted D is `h (s - p)` with `h = P.D`, `p` the plant P4 at that alpha_0 (#518's `F.PLANTS["P4"]`), and the phase model `K.fit` order 1 with scale `r/10`, as #518's `c3diag`. rms in degrees below.
- Cases: **failA** = the first 1.25 attempt of `p4a.json` (identical to P4b's); **failB** = the last 1.25 attempt of `p4a.json` (r 7.5e-4); **pass** = the first 1.2875 attempt with stages.

### Checks of step 1 (bars fixed here; `--mutate=` must fire the named check)

| id | what | bar | mutation that must fire it |
|---|---|---|---|
| X0 | production D on rebuilt points reproduces the record: rms of failA, failB, pass within 1 % of the stored stage-1 rms; for failA and pass the points equal #518's stored ones (`c3diag.json`) to 1e-15 and refit of the stored h gives the stored rms within 1 % | as stated | `pts_rotate` (the points rotated by one index against their h) |
| Q0 | `q_ref` does not depend on its start: `|q_ref(T)/q_ref(1.5 T) - 1|` at every table point (Im s 0.109 and 0.4857; Re s +2e-2, 1e-2, 1e-3, 1e-5, 0, -1e-7, -1e-5, -1e-3, -2e-3, -4e-3, -6e-3, -8e-3, -1e-2, -1.5e-2, -2e-2, -3e-2) | <= 1e-9 | `ray_real` (u = 1) |
| Q1 | production is off where it should be and not elsewhere, Im s 0.109 (the 1.25 star): max over Re s in {-8e-3, -1e-2} of `|q_prod/q_ref - 1|` >= 1e-2, and max over Re s in {+1e-3, 0, -1e-3} <= 1e-4 | as stated | `ray_real` |
| Q2 | at real-zero scale: `|q_prod/q_ref - 1|` <= 1e-5 for |Re s| <= 1e-5, Im s 0.4857 (#518's stage-0 centre at the 1.175 star; the stored root there has Im s 0.486381) | as stated | `no_V` (the potential dropped from `q_ref`) |
| X6 | the change: with `q_ref`, the rms of failA and of failB <= 0.2 deg (C3's bar, unchanged) and production rms / `q_ref` rms >= 3 | as stated | `ray_real` |
| X8 | control: pass with `q_ref` has rms <= 2 x the record's and `max |q_prod/q_ref - 1|` <= 1e-4 on its 16 points | as stated | `no_V` |
| X10 | dose and response, star 1.25, Im z0 0.1090, plant offset `p = z0 - 1.14e-3`, r 1e-3, 9 centres Re z0 = +2e-3, 0, -2e-3, -4e-3, -6e-3, -8e-3, -1e-2, -1.5e-2, -2e-2: (a) production rms <= 0.2 deg at Re z0 >= -2e-3 and >= 1 deg at -2e-2, the first centre above 0.2 deg lies in [-1.5e-2, -4e-3]; (b) `q_ref` rms <= 0.2 deg at all 9; (c) production / `q_ref` >= 3 at >= 3 centres | as stated | `ray_real` |
| B1 | bearing on the class of a root: #6's secant (`find_root`, rtol 1e-12, the #549 start from the stored root) at 1.30, 1.20 and 1.175 with production D and with the patched D: both roots pass the root bars (|D| <= 1e-8, last step <= 1e-10) and `|Re z_ref - Re z_prod| <= 0.1 Re z_prod` | as stated | `no_V` |

Not checks, reported: the Re s at which `|q_prod/q_ref - 1|` first exceeds 1e-6, 1e-4, 1e-2 for each Im s; the rms of each ring pair; `|z_ref - z_prod|` at the three real stars.
Every mutation is a `--mutate=` flag of the same command. An expected exit is 1 for a mutation run (the named check FAIL) and 0 for the unmutated run when every check passes.

### The answer rule

- **C3X met**: X0, Q0, Q1, X6, X8, X10 pass. Then H_ric is the stated cause for the planted attempts (sufficient, `q` alone), and the three mutations fire their checks.
- **C3X not met**: any of them fails. Then the failure is reported with its numbers and step 2 runs with D as it is (production), the rule of step 2 unchanged.
- **Bearing on class**: B1 passing and Q2 passing mean the production `q` is accurate where a class is decided (|Re s| <= 1e-5) to the stated bars, and a C3 miss at |Re s| of 1e-2 does not change a
  root at Re s of 1e-8 to 1e-10; B1 or Q2 failing means the class of a root there depends on the `q` start, which is then reported as the finding.

### Run plan (queue `lists/A.txt`, `lists/B.txt`; two lanes)

| job | command (all from `phase2/nonradial`) | purpose |
|---|---|---|
| `qtable` | `compact_polar_touch551.py qtable` | Q0, Q1, Q2 (no D) |
| `c3x` | `... c3x` | X0, X6, X8 (3 cases, 16 D calls each for production and patched, about 10 min) |
| `dose_prod`, `dose_ref` | `... dose --which=prod`, `--which=ref` | X10 (144 D calls each) |
| `dosecheck` | `... dosecheck` | X10 from the two jsons |
| `bearing` | `... bearing` | B1 (6 roots) |
| mutations | `qtable --mutate=ray_real`, `qtable --mutate=no_V`, `c3x --mutate=pts_rotate`, `c3x --mutate=ray_real`, `c3x --mutate=no_V`, `dose --which=ref --mutate=ray_real` + `dosecheck`, `bearing --mutate=no_V` | each named check fires |

Compute: counted as the summed run time of logged jobs (`queue.log`, `done/`) plus a bound of 1800 s for the development runs in `dev/` (two probes of seconds each and the stored-data looks).
Cap for the task 6 h. Never kill anything because of memory.

### Amendments before the first run of record

- Q2's Im s 0.4857 was described as the 1.175 star's c03. It is #518's stage-0 centre there; the stored root has Im s 0.486381. The bar and the point are unchanged.
- Development look 4 above added after the `qtable` dev run.

## Declaration, part 2: step 2

Written after step 1 and before any step-2 run (see the commit log of this folder).
