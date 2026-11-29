# I375-rpi5: radius of convergence of the conical series through F(0) = ±1 (Taylor to k = 60, Domb–Sykes and Padé, planted series, ODE check)

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i375-*`. Issue https://github.com/nmoinvaz/negative-mass/issues/375 . Worktree
`~/Source/negative-mass-i375`, branch `wip/i375-series-radius`, script `notes/warp/conical_series_radius.py` frozen at
commit 3539309 (sha256 bf6c9b9d080b9cdb29e339eea1d4ed8e1a65ecaacffd73dfdb19f217487421c3) before the runs of record.
Python 3.14.10, sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1.

## 0. Order of events, stated plainly

1. I read the issue, `conical_global.md` (#167: §1 the printed N, §2 the F(0) = ±1 rows, §4 the even solution),
   `conical_eta0.md` (#185) and #349's note (branch `wip/i349-closure-eta0`, a8099d6: §6 format, "conditional on a C^∞
   solution"). I read `det_classify.conical_N()` and `conical_global.py` `even_series` (lines 751–801) for the interface only.
2. **Exploration before any criterion existed** (`dev/explore/look1.py` … `look6.py`, `eng_dev.py`): I computed series for
   the members below and looked at their coefficient ratios, Hankel ratios and Padé poles (60 and 400 digits). What I
   saw: g = 1 and 2 have a real singularity on the negative axis and plain Domb–Sykes settles; g = 1/2, 1/4, 1/10 have
   ratios that change sign (a complex pair), plain Domb–Sykes does not settle and Padé poles show a pair; the even
   series in z = η² has ratios that jitter around −1 with growing amplitude, Padé shows a pair at |z| ≈ 0.85 and a real
   pole near z = −0.98. **So the choice of Padé as the second estimator, and the sign test, were made after I had seen
   that plain Domb–Sykes does not settle on these members.** What I had not seen when I wrote the thresholds: any
   verdict computed by the final script.
3. The member list is fixed here: g ∈ {1/10, 1/4, 1/2, 3/4, 1, 2, 4}; g = 3/4 and 4 were added to the five of the
   exploration to fill the gap between 1/2 and 1 and to go above 2.
4. The planted series, the estimators and the thresholds were written and run (`dev/dev_01_planted.log`,
   `dev_02_planted.log`: 7 planted series, collapse, even map, all pass). The thresholds in §2 come from those planted
   runs: the largest planted spread is half-range 0.0044 (L1) and 0.0058 (L2), the largest planted error 0.0038 (L2), so
   0.02 is 3.4 times the largest planted spread. Nothing was tuned on a member.
5. `dev/dev_04_members.log` (first member run) and `dev/dev_07_full_no_controls.log` (the same after the control fixes)
   show every check passing. **In that run the even solution's L2 half-range is 0.014**, 70 % of the threshold 0.02, and g = 1's
   L1 half-range is 0.053 (above the threshold, so g = 1 is settled by L2). Both numbers are seen; the thresholds were
   not changed after seeing them.
6. Development runs of every control (`dev/dev_05_*`, `dev_06_*`, `dev_08_*`) computed the effects declared in §5. Three
   things changed because of them, all before this README: (a) `radius` passed under `ds-index`, `ds-settle` and
   `pade-scale` because `agree` was a numpy bool (`np.False_ is not False`); fixed with `bool()`, which made `radius`
   fire. (b) `pade-dps` (Padé at 60 digits) fired nothing (estimates unchanged at 30 digits and up; 20 digits aborts with
   "matrix is numerically singular"), so it was replaced by `pade-double` (input rounded to double). (c) `even-map` was
   added because the even-series conversion R_η = √R_z had no control.
7. This README is committed to negative-mass-raw before the first run of record. Then: run_01 (the planted checks and
   N against the printed a_3 … a_0), the post of its result, the post "criteria declared", run_02 (all checks, then all
   controls, series dumped to `logs/series_02/`).

## 1. What is computed

N(F, F′, F″; η) = 8ρ⁶ det R₃ for u = F(x/ρ), η = x/ρ: `det_classify.conical_N()`, a cubic in F″ with 32 monomials.
Members, all solutions of N = 0 as formal series:

| member | start | series | variable |
|---|---|---|---|
| even | F(0) = 1, F′(0) = 0, F″(0) = 4/5 (b₁ = 2/5 from 64b³(5b − 2) = 0) | to z⁶⁰ = η¹²⁰ | z = η² |
| g = 1/10, 1/4, 1/2, 3/4, 1, 2, 4 | F(0) = 1, F′(0) = g | to η⁶⁰ | η |
| F(0) = −1, F′(0) = ±g, F(0) = 1, F′(0) = −g | by the mirror maps, **computed** in `symmetry` at g = 1 and 1/2 to η³⁰ | | |

Coefficients are exact `fractions.Fraction`. Order j of N is linear in the one new coefficient (a_{j+1} for the family,
slope 12 j (j + 1) g³; a_{2k} at order 2k + 2 for the even solution); it is solved from three trial values with a
linearity test at every step. The final residual of N is exactly 0 through the order reached.

**Estimators** (series c_0 … c_60 in x = η or z):

- **L1, Domb–Sykes.** r_k = c_k / c_{k−1}, k = 2 … 60, fitted by a polynomial in u = 1/k of degree d ∈ {1, 2, 3} over
  k ≥ k1 ∈ {20, 25, 30, 35, 40}: 15 fits. The intercept is 1/x_s, R = |x_s|; the exponent is a = −1 − a₁/a₀ for
  f ~ (x_s − x)^a. Centre: k1 = 30, d = 2. **Spread** = (max − min)/(2 R) of the 15 values of |x_s|: a spread over fit
  choices, not an enclosure. L1 is *settled* iff the last 20 ratios keep one sign and the half-range ≤ 0.02.
- **L2, Padé.** The [n/n] approximant from the exact coefficients at 150 digits, poles as roots of the denominator
  (mpmath `polyroots` at 210 digits), n = 20 … 30. A pole is *stable* if the [n+1/n+1] and [n+2/n+2] approximants each
  have a pole within 2 % of its modulus (Froissart doublets are not). The estimate at n is the modulus of the nearest
  stable pole: n = 20 … 28, nine values. R = their median; spread = (max − min)/(2 R), over n, not an enclosure. L2 is
  *settled* iff at least 5 estimates exist and the half-range ≤ 0.02. The angle of the pole is reported.
- **Verdict.** L1 if L1 is settled, else L2 if L2 is settled, else COLLAPSED. If both are settled they must agree within
  5 %. For the even solution R_η = √R_z.

The issue's "collapse" (ratios that do not settle) is the failure of L1 alone; COLLAPSED here is the failure of both.
Every member's L1 and L2 numbers are printed whatever the verdict. A Domb–Sykes or Padé radius is *numerical
evidence*, from 60 coefficients; it is not a proof of convergence.

**Information only, no pass or fail:** at an L1-settled real singularity η*, #167's exponent α = 2/(η*² + 4) for an
F → 0 singularity, next to the fitted exponent.

## 2. Thresholds and where they come from

| quantity | value | origin |
|---|---|---|
| L1 and L2 half-range (settled) | 0.02 | 3.4 × the largest planted spread (0.0058), §0 item 4 |
| planted R error, L1 and L2 | 0.02 | largest planted error 0.0038 (L2) |
| planted exponent error | 0.05 | the three planted reals give −0.5, −0.5, 0.4 to the digits printed |
| L1 against L2 | 0.05 | largest planted L2 relative error 0.0038 (L1 exact on the reals) |
| stable pole | 2 % of the modulus | chosen with the planted cases, not tuned on members |
| integration against the series | 1e-10 | the issue |
| Padé 150 against 300 digits, same estimates | 1e-12 | the unmutated difference is 0.0e+00 on all 8 members (dev_07) |

## 3. Checks and what passes

| check | what it does | passes iff |
|---|---|---|
| `n_printed` | the coefficients of F″³, F″², F″, 1 in N against the printed a_3, a_2, a_1, a_0 of `conical_global.md` §1 (typed) | all four equal as polynomials |
| `planted_series` | the same L1, L2 and verdict code on exact planted series: real on both axes (exponents −1/2, −1/2, +2/5), a pair near each axis, a pair beside a real singularity (the even solution's picture), a real one under a farther pair, a seeded random series (must COLLAPSE), and 1/(1 + 4z) for the even map | verdict as expected, R within 0.02 for L1 (if L1) and L2, exponent within 0.05 on the reals |
| `planted_ode` | the engine on the cubic (F F″ − 3F′²)(F″ + 1 + η)(F″ + 4F) = 0 with the exact solution (1 − 19η/10)^(−1/2): engine equals the binomial series to η⁶⁰, N_p = 0 through η⁵⁸, L1 and L2 give 10/19, the integrator reproduces the closed form | all of these; integration error ≤ 1e-10 |
| `taylor` | each member: N = 0 exactly, linear at every step; family: a_2 = 1/12 − g²/2 and every slope 12 j (j + 1) g³ (typed); even: 1, 2/5, −22/125, 998/10625 (typed) | all |
| `symmetry` | (F(0), F′(0)) = (1, −g), (−1, g), (−1, −g) computed by the engine equal F(−η), −F(−η), −F(η) of (1, g) through η³⁰, g = 1 and 1/2 | exact equality |
| `pade_precision` | stable estimates n = 22 … 24 at 150 and at 300 digits, each member | same n, difference ≤ 1e-12 |
| `radius` | L1, L2, verdict for each member | verdict ≠ COLLAPSED, and L1 within 5 % of L2 when both are settled |
| `integrate` | from η = ±0.01 (series F, F′) the ODE N = 0 (DOP853, rtol 1e-13, F″ = the real root of the cubic nearest the series' F″) to 6 points per side up to R_lo/2, R_lo the lower end of the verdict level's range | max \|ΔF\|, \|ΔF′\| ≤ 1e-10 |

## 4. Shared, and not shared

The series and the integrator both use N from `det_classify.conical_N()`; `n_printed` checks N against the printed
a_3 … a_0 of #167, which were typed from the note. The engine (recursion in exact rationals) and the integrator
(numerical roots of the cubic) share no code; their agreement is `integrate`. L1 and L2 share only the coefficients.
`planted_ode` runs the whole chain (engine, L1, L2, integrator) on a cubic with a known solution. The ODE integration
does not test the radius: it stops at R_lo/2.

## 5. Controls (`--mutate=NAME`), declared effects

Each control runs the listed checks on the listed members in its own process; the set of failing checks must equal the
declared set. The declared sets are the sets measured in `dev/` and copied.

| control | what it breaks | runs on | declared to fail | measured in |
|---|---|---|---|---|
| `n-c33` | N built with c33 = 3 instead of 2 | n_printed | n_printed | dev_05_n-c33 |
| `ds-index` | L1 ratio c_k/c_{k−2} (R² instead of R; planted R 3/2 gives 2.25) | planted_series, planted_ode, radius; even, 1/2, 2 | all three | dev_06_ds-index |
| `ds-window` | L1 fits k ≥ 4 … 12 | same | planted_series, radius | dev_06_ds-window |
| `ds-settle` | L1 settles without the sign test and half-range | planted_series, radius; even, 1/2, 2 | both | dev_06_ds-settle |
| `pade-scale` | Padé input c_k 2^k (radius halved) | planted_series, planted_ode, radius; even, 1/2, 2 | all three | dev_06_pade-scale |
| `pade-stable` | Padé takes any nearest pole | planted_series, radius; even, 1/2, 2 | both | dev_05_pade-stable |
| `pade-double` | Padé input rounded to double (the 300-digit side is not mutated) | planted_series, pade_precision; even, 1/2, 2 | both | dev_08_pade-double |
| `even-map` | R_η = R_z for a z-series | planted_series | planted_series | dev_08_even-map |
| `plant-series` | planted ODE series c_7 × 1.001 | planted_ode | planted_ode | dev_05_plant-series |
| `ode-coef` | one coefficient of the integrated ODE × (1 + 1e-4) | planted_ode, integrate; even, 1/2, 2 | both | dev_05_ode-coef |
| `tay-a2` | typed a_2 = 1/12 − g² | taylor; 1, 1/2 | taylor | dev_05_tay-a2 |
| `tay-slope` | typed slope 12 j (j + 2) g³ | taylor; 1, 1/2 | taylor | dev_05_tay-slope |
| `tay-even` | typed even coefficient −21/125 | taylor; even | taylor | dev_05_tay-even |
| `sym-sign` | sign of the F(0) = −1 mirror targets flipped | symmetry | symmetry | dev_05_sym-sign |

Check-to-control map (`python3 notes/warp/conical_series_radius.py --map`): every check has at least one control that
fails it: n_printed (1), planted_series (7), planted_ode (4), taylor (3), symmetry (1), pade_precision (1),
radius (5), integrate (1). `ds-window` does not fail `planted_ode`, and `pade-stable` does not make the planted random
series pass (its half-range stays 0.42): the planted collapse is fired by `ds-settle`.

## 6. Files

```
README.md                this file
launch_record.sh N ARGS  runs the frozen script, logs/run_N.{log,err,rc,sha,time}
dev/                     development logs (§0) and dev/explore/ (the exploration scripts, scratch, unedited)
logs/                    runs of record
```

run_01: `launch_record.sh 1 --only=n_printed,planted_series,planted_ode`. run_02: `launch_record.sh 2 --dump=logs/series_02`
(all checks on all 8 members, then the 14 controls). Rerun from `~/Source/negative-mass-i375`:
`~/Source/negative-mass-venv314/bin/python notes/warp/conical_series_radius.py --no-controls` (5 min with a series cache,
longer without), `--only=a,b`, `--members=even,1/2`, `--control=NAME`, no flag (checks and controls).

## 7. Runs of record

| run | what | exit | wall | script | files |
|---|---|---|---|---|---|
| run_01 | `--only=n_printed,planted_series,planted_ode --no-controls` | 0 | 1 m 52 s | 3539309, sha256 bf6c9b9d… | logs/run_1.{log,err,rc,sha,time} |
| run_02 | all 8 checks on all 8 members (601 s), then the 14 controls, `--dump` | 0 | 42 m 28 s | 3539309 | logs/run_2.{log,err,rc,sha,time}, logs/series_02/series.json |

run_02: 8 of 8 checks pass; 14 of 14 controls fire on target (declared set = measured set). Its radius table equals the development table
(`dev/dev_07_full_no_controls.log`) digit for digit. The note and output of record are `notes/warp/conical_series_radius.md` and
`conical_series_radius_output.txt` on branch `wip/i375-series-radius` (b7ff11a; the output is a copy of `logs/run_2.log`).

The graph: `python3 graph_ratios.py logs/series_02/series.json logs/run_2.log conical_series_radius.svg` (stdout in `logs/graph_run2.txt`), the
house style of the `/arriba:graph-data` skill with its `data_graphs.py` vendored unchanged. I could not render the SVG on this machine
(headless Firefox timed out); it was checked structurally (well-formed XML, no overlapping text boxes by the primitives' own text width).
