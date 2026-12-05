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

Written after step 1's C3X checks were read (see "Step 1 at the time of this declaration" below) and before any step-2 run. The commit log of this folder orders the two.
Step 2 runs with #6's D as it is (production `zerilli_q`), whatever step 1 returned: the task fixes the solver, and B1 reports whether the `q` start moves a root.
The script is `compact_polar_touch551_cls.py`, imported modules unchanged (#518's `compact_polar_follow518.py` and everything it imports).

### Step 1 at the time of this declaration

At the time of writing, 2026-12-04 19:57 (queue.log has the times):
- Run of record, unmutated: X0, Q0, Q1, Q2, X6, X8, X10b and X10c PASS. **X10a FAILS**: production rms returns to 0.006 deg at Re z0 = -1.5e-2 and -2e-2 (the bar asked for >= 1 deg at -2e-2).
  The rms is above 0.2 deg only at Re z0 = -4e-3 .. -1e-2 (0.30, 48.8, 6.9, 0.14 deg); beyond it production `q` is on the other branch (|q_prod/q_ref - 1| about 2, `qtable`) but smooth, so the phase fit is clean again.
  The prediction of a monotone rise was wrong. The bar is not changed.
- By the answer rule of step 1, **C3X is not met**. The failure is reported on the issue, and step 2 runs on production D with the rule below unchanged.
  What the data support, short of C3X: with `q_ref` the failing attempts' rms falls 59 to 93 times (X6), the passing attempt is unchanged (X8), and production is off where Re s is below -4e-3 at Im s 0.109.
- Mutations fired so far: `qtable --mutate=ray_real` (Q0, Q1), `qtable --mutate=no_V` (Q1, Q2), `c3x --mutate=pts_rotate` (X0, X6, X8). Pending at the time of writing: `c3x_ray_real`, `c3x_no_V`, `dose_ref_ray_real` + `dosecheck_ray_real`, `bearing` (B1), `bearing_no_V`.
- Step 2 does not wait for B1: it runs on production D whatever B1 returns, and B1 is reported beside it.

### The question, the stars, the class

c03 is the l = 3 even-parity zero of #6's D that starts at 3.0539e-8 + 0.387770 i at alpha_0 = 1.30 (the same zero #518 followed). It is **growing** if Re s > 0 and **decaying** if Re s < 0.
A star is classified under rule R1 to R5 below, or reported **undetermined**. Nothing else is a class, and |D| <= 1e-8 is not used (it is recorded in every record).
Stars are 4-decimal alpha_0 values built as #512 and #520 built them (`F.ensure_star`; the snapshots of #518 are the copies in `stars551/snap`).

| tier | stars | when |
|---|---|---|
| 1 | 1.2000, 1.1938, 1.1875, 1.1812, 1.1750 | always |
| 2 | 1.1969, 1.1906, 1.1844, 1.1781 | only while counted compute + 30 min <= 6 h at the start of the job. Order: first the two tier-2 stars beside the tier-1 star with the smallest Re s among those with a converged root (R1), then the others by distance to that star, ties toward larger alpha_0. Nothing is added after seeing data. |

Why these: #518 has the 1.20 root (Re s +1.84e-9, one variant over the bars), the 1.175 root (+2.31e-10, variant stalled), the near-touch looks at 1.1875 (+2.52e-10, |D| = 3.5e-8) and 1.1812 (compass root +2.2e-12, ring winding +1).
The grid is not a bracket search by bisection: it is fixed, so the answer cannot follow the data.

### The rule (per star; all of R1 to R5 for a class)

| id | quantity | bar |
|---|---|---|
| R1 | the root: #518's compass at rtol 1e-10 from the extrapolated root of the neighbor (outer radius r1 = the step from the previous root, at least 3e-3; the second star of a chain uses 2e-2 as #518's first step did), then #502's secant at rtol 1e-12 (the #549 needle polish), `M.attempt` unchanged. The first star of a chain starts the secant from #518's stored root, no compass | status converged; last secant step <= 1e-10; the root within r1 of the compass start (within 1e-6 of #518's stored root for a first star), so it is c03 and not another zero. No |D| bar. |
| R2 | the 8 variants (`T.run_variants`: the `CP.VARIANTS` entries and zerilli x2, x4, x8; rtol 1e-12) from the root | all 8 converged with last step <= 1e-10; the base and the 8 roots on one side of Re s = 0 (none at 0); spread (max distance of a variant root from the base) <= 1e-8 and < Re s / 10 in absolute value (the sign is resolved). |
| R3 | ring of radius 1e-8 about the root, 8 points, winding of D at rtol 1e-10 and at rtol 1e-12 | +1 at both |
| R4 | winding of D around the box R (Re s in [0, 1e-7], Im s within 1e-7 of the root's) and the box L (Re s in [-1e-7, 0]), at rtol 1e-10 and at rtol 1e-12 (#518's `box_edges`, `K.box_winding`) | each count within 1e-6 of an integer; largest phase step <= pi/3; the counts equal at the two tolerances; (R, L) = (1, 0) or (0, 1) |
| R5 | the class of the root (sign of Re s) against the class of the boxes ((1, 0) growing, (0, 1) decaying) | equal |

All of R1 to R5 pass: the class is the root's sign. Any fails: **undetermined**, with the failing ids in the record.
Re s of a classified star is the base root's. The 8 variant roots, the ring and the box are the three independent routes named in the task; the ring and the box share D with the root, so they check the count, not D.
A **bracket** is reported when two adjacent classified stars (no classified star between) have opposite classes, as (alpha_lo, alpha_hi) with the box counts at both, and with any undetermined stars between them named.
If no two classified stars differ, the report says so and gives the star of smallest Re s with its class or its failed ids. The answer to "does c03 cross near alpha_0 = 1.18" is then: not on this grid.
Status word for everything here: numerical evidence.

### Planted truth first (synthetic D, no star; `synth`), run before any star

Planted zeros p at Re p = +-{1e-9, 1e-10, 1e-11, 3e-12, 1e-12, 3e-13, 1e-13}, Im p 0.4864 +- 0.003, both of #518's planted forms (holomorphic and cone), three repeats (84 rows).
The root finder (#366's secant, as the real code) runs on the planted D without noise and the 8 variant roots are the plant plus a jitter of 1e-13 per axis; the ring and the box run on the plant with relative noise 6e-6 (#518's).
The decision code, ring part, box part and secant are the ones the stars use.

| id | check | bar | mutation (fires it) |
|---|---|---|---|
| S1 | the class is never the wrong sign | 84 of 84 are the planted class or undetermined | `synth_mirror` (the zero planted at -Re p) |
| S2 | the planted sign is returned where the jitter resolves it | class = planted sign at every |Re p| >= 1e-11 | `synth_jitter` (jitter 1e-9) |
| S3 | the rule refuses where the jitter does not resolve | class undetermined at every |Re p| <= 3e-13 | `synth_nospread` (variant roots all equal to the base) |
| S4 | the root finder recovers the plant | error <= 1e-12 at |Re p| >= 1e-11 | `synth_noisyroot` (the secant runs on the noisy D) |

Not constrained, reported: the class returned at |Re p| in (3e-13, 1e-11), which is where the rule's resolution (spread < |Re s| / 10) switches on.

### Mutations on the star code (each must fire its check)

| mutation | where | fires | how it is run |
|---|---|---|---|
| `root_last` | `verdict` | R1 | the base root's last step set to 1e-8, on every star |
| `root_far` | `verdict` | R1 | the root's distance from its start set to 3 r1, on every star |
| `variant_shift` | `verdict` | R2 | variant 0's root moved by 3e-8, on every star |
| `ring_shift` | `star --record-in` | R3 | ring moved 3e-8 off the root, both tolerances |
| `ring_conj` | `star --record-in` | R3 | D conjugated on the ring |
| `box_shift` | `star --record-in --tols=1e-10` | R4 | boxes moved 1e-6 off, rtol 1e-10 (the rtol 1e-12 counts stay from the unmutated record) |
| `box_conj` | `star --record-in --tols=1e-10` | R4 | D conjugated on the boxes |
| `box_coarse` | `star --record-in --tols=1e-10` | R4 | the phase-step control set to 3.0 (the step bound pi/3 must fail) |
| `count_split` | `verdict` | R4 | the rtol 1e-12 count of R raised by 1 |
| `cls_flip` | `verdict` | R5 | the root's class flipped |
| `sign_flip` | `verdict` | R5 (and R2) | Re s of the base root negated |

The star mutations run at the first tier-1 star whose unmutated record has R3 and R4 passing; the verdict mutations run on all records. A mutation run exits 1 when the named check fires.
Compass-level mutations of #518 (`compass_conj`, `compass_shift`, ...) are not rerun: #518's registered set stands and R1 does not use the compass beyond the start.

### Run plan

Lane C (`lists/C.txt`) and lane D (`lists/D.txt`), two processes at nice 10 with one thread each, the same launcher; step 1's lanes A and B finish first or run beside them within the 2-process cap (a lane starts only when fewer than 2 of mine run).

1. `synth` and its four mutations (CPU only, seconds).
2. Chain 1 (lane C): 1.2000 (from #518's stored root, no compass), then 1.1938, then 1.1875 (each `--prev-json` the previous record).
   Chain 2 (lane D): 1.1750 (from #518's stored root), then 1.1812 (`--r1=2e-2`); chain 1's 1.1938 also takes `--r1=2e-2`.
   Each star is one job: `star --alpha=A (--from518 | --prev-json=J) --out=runs/star_A.json` with parts root, variants, ring, box (about 25 min estimated).
3. Mutation runs on the star code at the first star with R3, R4 passing; `verdict` on all records and its four mutations.
4. Tier 2 by the order above, if compute allows.
5. Summary script, note, figures from files with producing scripts.

Compute: as in step 1 (summed job time of logged jobs, plus 1800 s for `dev/`), cap 6 h for the whole task, stop and report at 6 h.

### Answer rule for step 2

- Answer in the closing comment: the classes on the grid, the star of smallest Re s with its class, and either the bracket or "no bracket on this grid" with the stars undetermined and the failing ids.
- A crossing is not claimed from a sign change of the root alone: a bracket needs R1 to R5 at both stars.
- A failed check of a real star is a result. No bar is changed after a star has run.

### Amendment before the first step-2 run

- The star jobs of `lists/C.txt` and `lists/D.txt` run through `scripts/gated.sh`: they run only if `synth` exited 0 and its four mutations exited 1, else they exit 4 without running (planted truth before real data).
- Lane C starts when step 1's lane A has ended and lane D when lane B has ended (`scripts/after.sh`), so at most 2 of my processes run.

### Amendment 2 before any star run (2026-12-04, after the planted check ran)

- `synth` PASSES S1 to S4 (84 of 84 each; root error <= 1.4e-19 at |Re p| >= 1e-11). `synth_mirror`, `synth_jitter`, `synth_nospread` exit 1 (S1, S2, S3 fire) as registered.
- **The registered mutation `synth_noisyroot` did not fire S4** (exit 0, root error <= 2.4e-19): relative noise multiplies D and leaves its zero in place. It is kept, reported as not firing.
- Added control `synth_offsetroot` (the secant runs on D + 1e-10, which moves a holomorphic zero by 1e-10; S4's bar is 1e-12). The gate of `scripts/gated.sh` now requires `synth_offsetroot` (exit 1) in place of `synth_noisyroot`.
- The first three star jobs found the old gate closed (exit 4, no D evaluated); their logs and exit files are kept as `logs/star_*.gated1.log`, `done/star_*.gated1.rc`. No bar changed.

### Amendment 3: route 2 for a rejected compass candidate (2026-12-04, after star 1.1938 ran; written before any route-2 run)

What happened. Star 1.1938 (`star_1.1938`, registered route) ended at R1 FAIL. The compass stages 0 to 2 ran (stage 0 at r 2e-2 has rms 85.9 deg, stages 1 and 2 0.023 and 0.000 deg) and reached the candidate +3.7596e-9 + 0.464051 i, 6.5e-3 from the start.
Its verify ring (radius 1e-8) found winding 0 and an order-0 shift of 1.01e-8, so the candidate is about 1e-8 from the zero, as far as that ring can see. `M.attempt` then returns status `compass` and starts no secant.
The star is undetermined by the registered route, and that record stays (`runs/star_1.1938.json`, `logs/star_1.1938.log`).

The change. The compass verify ring is #518's check on a start. The task's rule is on the root (variants, ring, box), so a rejected candidate is also tried as a start:

- **Route 2.** If the compass verify rejects the candidate (status `compass`), the secant of R1 (rtol 1e-12, `M.attempt` with `first=True`, so no compass) starts from that candidate. It is a new part `route2` of `star --record-in=<the rejected record> --parts=route2,variants,ring,box`, written to a new record `star_<alpha>_r2.json`. The record carries `route: 2`.
- **Unchanged.** R1 (status converged, last step <= 1e-10, root within r1 of the extrapolated start), R2, R3, R4, R5 and every bar. The root of a route-2 record is classified by the same five checks, so a root from a start the compass doubted is accepted only if its variants, ring and boxes agree.
- **Reported.** The class of a route-2 star is labelled `route 2` in the table and the closing comment. The registered-route verdict (undetermined) of the same star is given beside it. A bracket that needs a route-2 star says so.
- Route 2 is used only where the registered route returned status `compass`. A star whose registered route converged keeps it.

Also: the job `star_1.1875` started from the one-point history of the failed 1.1938 record (predicted root = 1.2000's, compass r1 3e-3, the root is about 1.5e-2 away) and was stopped by PID after 121 s (rc 143); its log is `logs/star_1.1875.aborted.log`. It is rerun after the route-2 record of 1.1938 exists, with that record as `--prev-json` (two history points). Its 121 s count in the compute.

The mutations of the registered set apply to route-2 records through `verdict` (`root_last`, `root_far`, `variant_shift`, `cls_flip`, `sign_flip`, `count_split`) and through `star --record-in` (`ring_*`, `box_*`), as for any record.

### Amendment 4: route 2 re-centers once, with a planted test first (2026-12-04, after one run of amendment 3's route 2; written before the next run)

What happened to amendment 3's route 2 (the secant from the rejected candidate). One run, `star_1.1938_r2` (files kept as `*_r2.stopped.*`): the secant started 1e-8 from the zero, on the plateau of D (|D| 3e-3 to 5e-3 within 1e-8 of the zero),
ran to its 42-evaluation cap, and returned status `converged` with last step 1.6e-6 and |D| 5.3e-3 at Re s +2.77e-7, 9.2e-7 from the candidate. That is not a root: R1's last-step bar (1e-10) fails.
I stopped the job during its variants part by PID (rc 143); the next job `star_1.1875` then started from that record's history, which held the non-root, and was stopped by PID after 8 s (`logs/star_1.1875.aborted2.log`). Both stops count in the compute.
The secant from a start 1e-8 off does not converge on D's plateau, so amendment 3's route 2 is withdrawn.

Route 2 as of this amendment. The compass verify ring (radius 1e-8, order-0 fit) of a rejected candidate also estimates where the zero is (its order-0 shift, 1.01e-8 at 1.1938). Route 2 then:

1. takes that estimate as the new center (one re-centering, no iteration);
2. runs the same verify ring about it and applies #518's bars unchanged (winding +1, order-0 shift <= BAR_C = 1e-9);
3. only if both hold, starts the secant (`M.attempt` with `first=True`) from the new center. Otherwise the star keeps status `compass`, and R1 fails.

Then R1 to R5 stand, as in amendment 3. A route-2 record carries `route: 2`.

Planted test of route 2 before any star uses it (`plant2`). The known answer is star 1.2000's accepted root (R1 to R5 pass; found from #518's stored root, not by route 2):
a candidate is placed at offsets 3e-9, 1e-8, 3e-8 from it, in the directions +Re s and -Im s (6 runs), and route 2 runs from each.

| id | check | bar | mutation (fires it) |
|---|---|---|---|
| P2 | route 2 returns the known root from the offsets <= 1e-8 (4 runs) | each: status converged, last step <= 1e-10, root within 1e-10 of the known root. The 3e-8 runs are reported, with no bar | `r2_nocenter` (the verify ring keeps the rejected center; it must be rejected since the offset exceeds BAR_C) |

Stars use route 2 only if P2 passes and `r2_nocenter` fires it. If P2 fails, 1.1938 stays undetermined and the result is reported.

Two changes of the script that decide nothing: a root whose last step exceeds 1e-10 (R1 fails) is not appended to the chain history and its variants, ring and box are skipped (they would be computed about a non-root); the registered `root` part otherwise runs as before.
For `--mutate=r2_nocenter` on a star, the target is R1 (the rejected candidate is not re-centered, so status stays `compass`).

Lane D's star `star_1.1812` is registered-route and unaffected; if its compass verify rejects the candidate, route 2 applies to it afterwards, the same way.

### Amendment 5: P2 failed; starts of 1.1875 and 1.1812 (2026-12-04, written before either star runs)

P2 result (`runs/plant2.json`, `logs/plant2.log`, rc 1): FAIL, 2 of 4 runs at offsets <= 1e-8 pass the bar (offsets 3e-9: both pass, root error <= 1e-14; 3e-8: both pass, reported only).
The two failures: offset 1e-8 +Re (the re-centered verify ring still shifts 7.0e-9 > 1e-9, status `compass`); offset 1e-8 -Im (re-centering accepted, shift 1.4e-10, but the secant stopped at last step 4.4e-7, 4.4e-7 from the known root).
The pass at 3e-8 and the fail at 1e-8 are not monotone in the offset, and I did not isolate why (no further variant of route 2 is tried: the budget goes to the grid).
Consequence, as declared in amendment 4: **route 2 is not used on any star.** Star 1.1938 keeps its registered result (R1 FAIL: compass verify winding 0, shift 1.01e-8; undetermined).
Mutation `r2_nocenter` (`plant2_nocenter`): fires P2 (every run ends status `compass`).

Star 1.1812 under the registered route (`star_1.1812`, rc 1, from the one-point history {1.1750}, r1 = 2e-2 as the plan said): R1 FAIL. The stage-0 ring (r 2e-2, reaching Re s about -2e-2) shows winding -1 and rms 53 deg,
the same ring size and band where step 1 measured rms 85.9 deg with the Riccati branch of production `zerilli_q`; the compass walked 4.1e-2 from the start and ended at status `compass`.
So the registered start for 1.1812 cannot work in this form. Reason stated, change declared:

1. **1.1875** starts as the first star of a chain does (secant from a stored root, no compass): from #518's converged secant root at 1.1875, `runs/track_c03_dip1.json`
   (Re s +2.5169e-10, Im s 0.47107817, last step 5.3e-15, compass-to-secant distance 5.4e-15). #518 rejected it only on its |D| <= 1e-8 bar (|D| = 3.5e-8), a bar this task does not use.
   R1 as for 1.2000 and 1.1750: status converged, last step <= 1e-10, the root within 1e-6 of the stored root. `stored_root` reads the two #518 files `track_c03_down.json` and `track_c03_dip1.json`, nothing else.
2. **1.1812** is chained with the registered compass, `M.predict` and `M.r1_of` unchanged, from the accepted roots of 1.2000, 1.1750 and 1.1875 in that order (`--hist-from`; the Lagrange rule reads the last three, the nearest root, 1.1875, is last).
   Only roots that pass R1's own conditions enter the history. If 1.1875's R1 fails, the history is 1.2000 and 1.1750 and the star is run once on that.
   #518's compass root at 1.1812 (dipstar) is not used as a start: #518's secant from it ran 42 evaluations without converging, and route 2 failed the same way, so a repeat is expected to fail.
3. Tier 2 follows the plan's order after these two stars; its chains also read `--hist-from` with the nearest accepted roots, the nearest last.

Checks, bars and mutations are unchanged: R1 to R5, `ring_*`, `box_*` on the 1.2000 record, `root_last`, `root_far`, `variant_shift`, `cls_flip`, `sign_flip`, `count_split` on every record.
`--hist-from` and the second stored-root file are the only code changes; the 1.2000 and 1.1750 records were made without them and are kept.

### Amendment 6: route 3, a secant whose second point lies inside the needle (2026-12-04, after `trace_1.1812`; written before any route-3 run)

Cause found at 1.1812 (`logs/trace_1.1812.log`, `compact_polar_touch551_trace.py`, rc 0), from the verified compass root (Re s +6.319e-13, Im s 0.47855085896878, |D| 3.1e-7):
#366's secant (`Z.secant`) puts its second point at s0 (1 + 1e-6), 4.8e-7 away. There |D| = 5.1e-3, the plateau of the needle. The iterates then run into a 4-cycle on the plateau (steps 3e-7 to 6e-7)
and stop at the evaluation cap (42 evaluations, last step 5.8e-7, Re s -8.0e-8, 251 s). With the second point at s0 + 1e-10 s0/|s0| the same start converges in 4 iterations to
Re s +6.103e-13, Im s 0.478550858968787, last step 8.6e-15, |D| 1.5e-7 (24 s). The needle is about 4e-10 wide: |D| 3.1e-7 at 2.3e-14 from the root gives a slope 1.3e7, and the plateau is 5.1e-3.
So the zero at 1.1812 exists and lies at Re s +6.1e-13 (one start, one second point; not yet a class). The registered 1.1812 failure (R1) was the compass route (production `zerilli_q` at r1 = 2e-2),
and `star_1.1812_h3`'s failure was this secant, from a compass root that passed its verify ring.
Hypothesis, not tested: the same second point is why the variants `phi_cut 1e-12` (1.1750, 1.1875) and `R x1.25` (1.1875) stall in R2 (their start, the base root, lies 1e-9 to 1e-8 from their own zero).

**Change (route 3).** `--route3` of `star` replaces `Z.secant` by `needle_secant`: #366's iteration unchanged (tolerance 1e-14, `nmax` 40) with the second point at s0 + 1e-10 s0/|s0|.
It applies to every secant of that run (the root, if the `root` part runs, and the 8 variants). No bar, check, mutation or start rule changes; R1 to R5 are evaluated by the same code.
Both results are kept: a record made with the registered secant stays as it is and its class is reported as the **registered** class; a route-3 record gets its own class, reported as the **amended** class.
The amended classes are post-hoc (the cause was found after the registered runs), and the answer says so.

**Scope.** (a) 1.1812: `star --hist-from=1.2000,1.1875,1.1750 --route3` (the compass as in amendment 5, then the needle secant). (b) 1.1875 and 1.1750: the variants only,
`--record-in <registered record> --parts variants --route3`; the root, ring and box of the registered record stay (their R1, R3, R4 passed). (c) 1.1781, if its registered R1 fails after a verified compass,
rerun with `--route3`, and if its R2 stalls, the variants rerun under route 3. (d) Tier-2 stars not yet started run with `--route3` from the start. Nothing is added after seeing data.

**Planted truth first (`plant3`), run before any route-3 star; the stars are gated on it.**

| id | check | bar | mutation (fires it) |
|---|---|---|---|
| P3a | a planted needle D = K u / sqrt(1 + abs(u)^2), u = (z - p) / w, p = 6.1e-13 + 0.4785508589688 i, w = 4e-10, K = 5.1e-3 (read off the trace), plus complex Gaussian noise of 3e-5 K per evaluation; starts at p + d (+Re and -Im), d = 1e-12, 1e-11, 1e-10, 3 seeds each (18 runs) | all 18 end within 1e-12 of p with last step <= 1e-10; d = 1e-9 (6 runs) reported, no bar | `p3_registered` (the registered secant on the same needle; must fail P3a) |
| P3b | `F.secant_fine` under route 3 on the real D at 1.2000, 1.1875 and 1.1750, from the registered record's root + 1e-11 (+Re and -Im), rtol 1e-12 (6 runs) | each status converged, last step <= 1e-10, within 1e-12 of the registered record's root | `p3_shift` (the known root moved by 1e-9; must fail P3b) |

`plant3 --skip-real` runs P3a only (no D of a star, seconds); its mutation `p3_registered` runs with it. A mutation run exits 1 when its check fails.
The gate `scripts/gated3.sh` runs a route-3 star only if `plant3` (full) exited 0, `plant3_registered` exited 1 and `plant3_shift` exited 1. A failed P3 is a result and route 3 is then not used.
The second-point displacement 1e-10 is the only value tried; if route 3 fails at a star the failure is reported and no other displacement is run.
Compute counts as before; tier 2 after these runs only within the cap (counted compute + 30 min <= 6 h at the start of the job).

### Amendment 7: a diagnostic of the stalled variants (2026-12-04, after `star_1.1781`, `star_1.1812_r3` variants; written before any run of it)

Results read before this declaration. `star_1.1781` (registered secant): R1, R3, R4, R5 pass; R2 FAILS, variants `phi_cut 1e-12` (last step 3.3e-4) and `R x1.25` (last step 7.4e-5, ended at Re s -2.6e-2) did not converge;
the other six agree with the base root (Re s +4.9786e-11) to 1e-17. `star_1.1812_r3` (route 3): the root converged (Re s +6.1004e-13, last step 6.7e-15, from the compass); seven of eight variants
agree with it to 1e-17; `phi_cut 1e-12` did not converge (last step 1.7e-7, |D| 3.5e-3, on the plateau). So route 3 fixed `R x1.25` at 1.1812 and not `phi_cut 1e-12`.
The hypothesis of amendment 6 (the second point is why those variants stall) is therefore true for `R x1.25` at 1.1812 and false for `phi_cut 1e-12`.
Reading P3a's offset 1e-9 (3 of 6 recover the plant), the likely cause for `phi_cut` is that its zero lies 1e-9 or more from the base root: the variant changes the matching radius (r_m 49 against 41), so D moves.
If so, R2's spread clause (spread < |Re s| / 10, Re s between 6e-13 and 2.5e-10 here) cannot hold at these stars whatever the finder does. This is a statement about the data and is tested here, not assumed.

**X-phi (diagnostic, no class, no R2 value).** `compact_polar_touch551_vzero.py` for a star record and a variant: rings of radius 1e-8, 1e-7, 1e-6 about the base root until the winding of the variant's D is +1;
the order-0 phase fit of that ring is the estimate of the variant's zero; one verify ring of 1e-8 about it (winding +1, shift <= 1e-9, as the compass); then route 3's secant from the estimate.
It reports the variant's root, the distance from the base root and whether R2's spread clause would hold. An estimator route (a ring fit) plus a secant, not R2's registered start: the registered R2 results stay as they are.
Runs: `phi_cut 1e-12` at 1.1781 (registered record) and at 1.1812 (route-3 record); at 1.1875 and 1.1750 only if the compute cap allows after the declared route-3 reruns.
Planted truth first, on a known answer: `--control` runs the same code with variant `base` (D = the base D) at 1.1781: PASS needs the rings to locate the zero, the verify ring ok, the secant converged with last step <= 1e-10,
and the root within 1e-12 of the base root. Mutation `--mutate=conj` (D conjugated on every ring, winding -1) must make the control exit 1. The `phi_cut` runs follow only if the control exits 0 and its mutation exits 1.
Nothing else changes: R1 to R5, route 3 and the grid stand. Tier-2 stars not yet run (1.1844, 1.1906, 1.1969) are not started: the cap leaves no room for a star (1.1781 took 2432 s counted).

Change to amendment 7's run list (2026-12-04, before any X-phi run): `vzero_phi_1.1781` is dropped. The route-3 rerun of 1.1781's variants converged `phi_cut 1e-12` at Re s +4.97861e-11,
6e-17 in Re s from the variant `base` root of the same run (Im s agrees to the 1e-13 printed), so that variant's zero is not displaced there and the diagnostic has no question left at 1.1781. The control and its mutation stay at 1.1781 (the code path is the same); the `phi_cut` run stays at 1.1812.

Control run 1 of X-phi (`vzero_ctl_1.1781`, log kept as `logs/vzero_ctl_1.1781.bug1.log`, rc 1): the rings located the zero (order-0 estimate Re s +4.97722e-11, 1.4e-14 from the base root), the verify ring was ok,
then the report line crashed (`TypeError`, the secant's complex root was passed to a pair reader). A bug of the script, not a failed check. One line fixed (`complex(r["s"])`); the control and its mutation rerun as
`vzero_ctl2_1.1781` and `vzero_ctl2_conj_1.1781`, and the `phi_cut` run's gate reads those. The first `vzero_ctl_conj_1.1781` (same code up to the crash point) runs as queued and is kept.

### Amendment 8: the verdict runs (2026-12-04, after `star_1.1750_r3` and before any `verdict` run of record)

Read before this declaration: the route-3 reruns of 1.1875, 1.1781 and 1.1750 pass R1 to R5 (growing); 1.1812 under route 3 fails R2 only (`phi_cut 1e-12` stalled, spread 5.89e-8); 1.1938 fails R1
(compass; its record has no root and no ring or box); 1.2000 passes (registered secant, unchanged). A trial of `verdict` on the six amended records wrote only to the scratchpad (it ran, no crash).
The task's rule is R1 to R5 as declared; the amended class below is the same rule with route 3's second point (amendment 6), post hoc, and says so wherever it is quoted.

Two verdict sets, both reported: **amended** = `star_1.2000`, `star_1.1938`, `star_1.1875_r3`, `star_1.1812_r3`, `star_1.1781_r3`, `star_1.1750_r3`; **registered** = `star_1.2000`, `star_1.1938`, `star_1.1875`,
`star_1.1812_h3`, `star_1.1781`, `star_1.1750` (the records of the registered secant, the 1.1812 one with the h3 compass).
Jobs (`lists/N.txt`, each exits 0 for the unmutated runs): `verdict_amended`, `verdict_registered`, `verdict_pass` (control: the amended records whose R1 to R5 all pass unmutated, 1.2000, 1.1875_r3, 1.1781_r3,
1.1750_r3; must give 4 growing).
Mutations (`verdict --mutate=`: `root_last`, `root_far`, `variant_shift`, `cls_flip`, `sign_flip`, `count_split`, each exits 1 when its target check fails on some record): run on `verdict_pass`'s four records
(`vm_<name>`), where the target passes unmutated, so a fire is the mutation's. The same six on the full amended set (`vma_<name>`), as declared in part 2, are reported too; there a fire is not evidence,
because 1.1938 already fails R1, R2, R4 and R5 and 1.1812 fails R2 unmutated. `sign_flip` fires R5 (and R2).
Bars: the six `vm_` mutations exit 1, `verdict_pass` exits 0 with 4 growing and no bracket. A mutation that does not fire is reported as a check that cannot fail.
Class reported for the grid is the amended one with the registered one beside it. A bracket needs two adjacent classified stars of opposite class; none is expected from the data read above, and none is sought
beyond what `verdict` finds.

## Results (2026-12-04; written after every job above finished; numbers are from `logs/` and `runs/`, exit codes from `done/`)

Counted compute 5.63 h of 6 h (`compact_polar_touch551_summary.py`: 18477 s logged + 1800 s for `dev/`). Tier-2 stars (1.1969, 1.1906, 1.1844) are not run: the start rule needs counted compute + 30 min <= 6 h, and 5.63 h + 0.5 h is over.

**Step 1 (C3X).** C3X is NOT met by the rule of part 1: X10a fails. Passed: X0 (3 of 3), Q0, Q1, Q2, X6 (failA 0.3206 -> 0.0054 deg, failB 0.3925 -> 0.0042 deg with `q_ref`; ratios 59.5 and 92.7), X8, X10b, X10c.
The cause H_ric is sufficient for the two planted misses (`q` alone moves them under the 0.2 deg bar) and `c3x --mutate=ray_real` brings 0.3925 deg back (X6 fires). X10a fails because the production error is not a dose that grows with
the negative Re s of the ring: production rms 0.0062 at Re z0 +2e-3 and 0, 0.0078 at -2e-3, 0.2989 at -4e-3, 48.82 at -6e-3, 6.94 at -8e-3, 0.139 at -1e-2, then 0.0060 and 0.0058 at -1.5e-2 and -2e-2 (the bar wanted >= 1 deg at -2e-2).
`q_ref` is 0.006 deg at all nine. So the real-axis Riccati integration is wrong on a band of Re s (-4e-3 to -1e-2 at this star) and right again beyond it. Mutations fired: `qtable_ray_real`, `qtable_no_V`, `c3x_pts_rotate`, `c3x_ray_real`, `c3x_no_V`, `dosecheck_ray_real`, `bearing_no_V`.
Bearing on the class of a root: B1 passes at 1.30 and 1.20 and fails at 1.175 on its |D| <= 1e-8 clause only (production |D| 2.2e-8); the Re s shift is -2.2e-16 against the limit 2.3e-11, and the prod and ref roots agree to <= 7e-14 at all three (Re s shift <= 4.7e-14). Q2 passes (<= 2.1e-6).
C3 does not move a root at |Re s| <= 1e-5. It bears on the class through the compass route: the registered 1.1938 compass failed stage-1 phase fit with rms 85.9 deg (r1 = 2e-2, ring points to Re s -2e-2) and the registered 1.1812 compass 53.2 deg.

**Step 2, amended class** (route-3 records; post hoc, see amendments 6 to 8) `verdict_amended`, exit 0:

| alpha_0 | Re s of the root | class | failed |
|---|---|---|---|
| 1.2000 | +1.8358e-09 | growing | none |
| 1.1938 | none (compass failed) | undetermined | R1 to R5 |
| 1.1875 | +2.5169e-10 | growing | none |
| 1.1812 | +6.1004e-13 | undetermined | R2 (`phi_cut 1e-12` last step 1.7e-7, spread 5.89e-8) |
| 1.1781 | +4.9786e-11 | growing | none |
| 1.1750 | +2.3069e-10 | growing | none |

No bracket. The classified star of smallest Re s is 1.1781 (+4.9786e-11, growing). 1.1812 has the smallest root (+6.1e-13) and R1, R3, R4 and R5 pass there (ring winding +1 at both tolerances, box (R, L) = (1, 0)); R2 fails on one variant.
**Registered class** (registered-secant records, `verdict_registered`): 1.2000 growing, the other five undetermined (R2 at 1.1875, 1.1781 and 1.1750; R1 to R5 at 1.1938 and at 1.1812_h3). No bracket.

**X-phi.** Control `vzero_ctl2_1.1781` exit 0 (root 2.3e-15 from the base root); `vzero_ctl2_conj_1.1781` exit 1 (fired). The first control `vzero_ctl_1.1781` crashed on a script bug (above), its log is kept.
`phi_cut 1e-12` at 1.1812: the ring estimate of the variant's zero is +6.171e-13 (7e-15 from the base root; verify ring winding +1, shift 8.4e-16). The route-3 secant from it did NOT converge: last step 1.85e-10 after 42 evaluations,
final point Re s -1.3465e-10 (1.39e-10 from the base root, the other side of Re s = 0). The script's log line prints `converged` for any return without an exception (`F.secant_fine`'s status); the record's `converged` field is false and is the result.
The word printed is fixed in the code after this run (`compact_polar_touch551_vzero.py` in branch commit 1c3bb6e, together with the note and the summary; its message does not name it); the log is unchanged. Reading: the variant's D has no secant root resolved at 1e-10 here, and the ring estimate does not separate it from the base root. Whether the variant's zero is displaced is not decided; a ring fit is an estimator, not an enclosure.

**Mutations and planted checks of step 2.** `synth` S1 to S4 pass (exit 0); `synth_mirror`, `synth_jitter`, `synth_nospread`, `synth_offsetroot` fire; `synth_noisyroot` does NOT fire S4 (exit 0). Star mutations at 1.2000 `ring_shift`, `ring_conj`, `box_shift`,
`box_conj`, `box_coarse` fire. `plant2` (route 2) FAILED, 2 of 4 (route 2 withdrawn; amendment 5); `plant2_nocenter` fired. `plant3` P3a 18 of 18 and P3b 6 of 6 pass, `plant3_registered` and `plant3_shift` fire. The six `verdict` mutations exit 1 on the four all-pass records
(`vm_*`); the same six exit 1 on the full set (`vma_*`), which is not evidence for the four whose target already fails on 1.1938 and 1.1812.
Quoted numbers: `compact_polar_touch551_output.txt` in the repository (produced by `compact_polar_touch551_summary.py`).

Correction to amendment 7's wording: at 1.1812 under route 3 the seven variants other than `phi_cut` agree with the base root to 1.4e-18 in Re s and 5e-13 in Im s (`R x1.25` is the Im s outlier); "1e-17" there meant Re s only.
