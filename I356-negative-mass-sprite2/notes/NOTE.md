# #356: Branch::Auto for multishoot's implicit module

Status words as in AGENTS.md. Section 'Design' predates every run of record; its copy is DESIGN.md (sha256 e528403443902cdf842ee04e468c450f0ab5d5122dc6a930036ebf5b6a86ce9d, saved 2026-12-25 19:37 UTC).


Written before any edit of `src/` and before any run of record. Status words as in AGENTS.md. Every number the runs
produce is **numerical evidence**; the bit-for-bit statements are checked by pinned digests.

## Design: 0. Premise, checked on af6bc68 (release 12.0.0)

- `src/implicit.rs` has `enum Branch { Project, Conserve }` (derives `Clone, Copy, Debug, PartialEq, Eq`), the default of
  `WalkOpts::new` is `Project`, and `form()` is the only place that reads it (the correction `y'' -= N / A0` and the
  `n_post` statistic). There is no `Auto`.
- `tests/implicit.rs` `recorded(br, mode)` (line 908) is `mode == Conserve && br in {K-B, R-B, R-D}`; `closed_form_lane`
  and `crossings_lane` print those cells as "(recorded, not gated)". The crossing list has K-B and R-B (2 each), so
  the recorded set is 9 closed-form cells (3 branches x f64, dd, qd) and 6 crossing cells (K-B, R-B x 3 lanes).
- #190's note, "NOT MET (2)", says Q-B, K-A, K-C, R-A and R-C cross a double root too and are met under `Conserve`,
  unexplained. This work measures whether `Auto` changes them (section 6, check X).

## Design: 1. The variant

```rust
pub enum Branch {
    Project,
    Conserve,
    /// `Conserve`, except at a step start where |A0| <= threshold * sqrt(eps) * (largest |A0| at a step start so far)
    Auto { threshold: f64 },
}
```

`Branch` loses `Eq` (an `f64` field); it keeps `Clone, Copy, Debug, PartialEq`. Adding a variant is a breaking change
for downstream exhaustive matches, and so is a new public field; the PR body says so. `Branch::AUTO` is the constant
`Auto { threshold: Branch::AUTO_THRESHOLD }` with `AUTO_THRESHOLD = 1e3`, fixed here before any run.
`Walker::new` panics on a NaN or negative threshold; `f64::INFINITY` is allowed.

**Unit.** The test is `|A0| <= threshold * sqrt(T::EPS) * a0_ref`, where `T::EPS` is the lane's unit roundoff and
`a0_ref` is the largest `|A0|` (as `f64`) read at a step start since the walk was built or `set_y` was called.

Why relative to the walk's own largest |A0|, and why in units of sqrt(eps):

- A local ratio cannot see these double roots. At a transversal crossing of two roots, `N = z^2 - w^2` with `w ~ x - x*`,
  `A0 = 2z`, the sum of `|terms of N|` and `|A0|^2 / |B|` all scale with the distance, so `|A0| / sqrt(|B| sum|terms|)`
  stays about sqrt 2 up to the crossing; `|A0| / sum|terms of A0|` is 1 for a single monomial. The size that the
  rounding of N is compared with is set earlier in the walk, where the terms were larger. So the reference must come from
  the walk, not the point. `a0_ref` costs one `max` per step and no evaluation.
- `Conserve` holds N at `N0 ~ eps S` (S the size of the terms where the rounding came in). For a double root, level set
  `N = N0` has its two roots apart by about `2 sqrt(N0 / |B|)`, so on the branch `|A0|` stays above about
  `2 sqrt(|B| N0)`, which is `sqrt(eps)` times the walk's scale of A0. Below a few of those the series radius is the
  distance to the crossing's complex pair, the steps shrink, and the walk follows the avoided crossing or ends `Tiny`.
  Hence the unit sqrt(eps) of the lane: the threshold is a lane-free multiple (f64 1.5e-8, dd 1.1e-16, qd 1.2e-32 per unit).
- Scale invariant: `N -> 2^e N` leaves every decision, and so every bit, unchanged (check S).
- The default 1e3 puts the switch where the previous step (at most a few times farther from the zero than this
  start, the step being a fraction of the series radius) was still two to three decades above the failure scale. It is a
  choice, not a fit: the grid of section 5 reports its neighbors but the default is not changed after a run. If the
  default fails an acceptance item, that is reported and an amendment is a separate, dated entry.

## Design: 2. Switch rule at a step, hysteresis, cost

- In `form()`, after `eval` of the uncorrected state: `a0_ref = max(a0_ref, |A0|)`; `project = (A0 != 0) && match branch
  { Project => true, Conserve => false, Auto{threshold} => |A0| <= threshold * sqrt(EPS) * a0_ref }`. The state whose A0 is
  read is the one at the step start before any correction, the same under every mode; a step's end is not looked at
  (the previous steps' starts, geometric toward a zero, are what bring the next one under the threshold).
- No hysteresis. After a correction N is back near the rounding of the current terms, so the next start reads small
  `|A0|` again anyway while the walk is near the zero, and above it once the walk is away; either mode is valid at any
  `A0`, so a flip near the threshold costs nothing but a changed bit pattern.
- Cost: a comparison and an `f64` max per step on top of what `form` already does (it evaluates N and A0 at every start in
  all modes for `n_rel_pre_max`). A `Conserve` step of `Auto` costs what a `Conserve` step costs; a corrected step costs what
  a `Project` step costs (one division, plus the `n_post` evaluation from the second step). A new counter
  `WalkOut::corrections` (the corrections `form` applied, a start formed twice counting twice) gives the number.
- A start at `A0 = 0` keeps the existing `ZeroPivot` stop; the correction is skipped there under every mode as before.

## Design: 3. The bit-for-bit promise

- `Project` and `Conserve` keep their bits: their code paths in `form` reduce to the same arithmetic in the same order.
  The pinned `DIGEST` of f64, dd, qd and od in `tests/implicit.rs` (`all_cells()` has all nine branches in both modes, plus
  both folds) stay unchanged, and no existing test is edited. Step counts are in the digests.
- `Auto { threshold: 0 }` is `Conserve` bit for bit (`|A0| <= 0` only at `A0 = 0`, where the correction is skipped), and
  `Auto { threshold: INFINITY }` is `Project` bit for bit. Both are checked by digest equality (controls C2, C3).
- `Auto` itself is pinned by a new digest per lane (taken on this x86_64 sprite, to be compared on aarch64 by the
  coordinator) and compared bitwise across default, `portable` and `+avx2,+fma`.

## Design: 4. Planted cases (same code path as the real problems: `Walker::run` on closed forms)

All of #190's: nine branches Q-A ... R-D of N1, N3, N4 from x = 0 to 3, hmax 0.3, landings 0.5, 1.5, 3; lanes f64 (kt 22,
tol 1e-14), dd (42, 1e-30), qd (80, 1e-62); bar = 1e6 eps; `closed_form`: `Stop::End`, error at the 3 landings <= bar,
`n_rel_max` <= bar; `crossings`: located, count equal, position within bar max(1, x).

New, with closed forms and no double root, for the step-count rule (section 5, rule B):

| case | N | branch | range | why |
|---|---|---|---|---|
| Q-A | N1 | y = exp(x^2/2) | 0..3 | #190's, hmax 0.3 |
| Q-A-free | N1 | same | 0..3 | hmax 1e300: the planner, not the cap, sets the steps |
| E-up | (y'' - y)(y'' - 2y) | y = exp(x) (y'' = y; the root 2y is never equal: y > 0) | 0..6 | no root meets |
| E-up-free | same | same | 0..6 | hmax 1e300 |
| E-down | (y'' - y)(y'' - 2y) | y = exp(-x) | 0..40 | |A0| falls by 1e-17: probes a spurious correction |
| E-down-free | same | same | 0..40 | hmax 1e300 |

`E`'s N is `y''^2 - 3 y y'' + 2 y^2` (monomials (0,0,2), (1,0,1), (2,0,0)); exact state `(e^{+-x}, +-e^{+-x}, e^{+-x})`,
errors judged by the same `rel_err` against the closed form at the end with bar 1e6 eps (check E must itself pass under
`Conserve`, `Project` and `Auto`, or the case is dropped from rule B and reported).

Scale case S: K-B with every coefficient of N times 2^-100 and 2^+100 (`RealEq`, exact), lanes f64, dd, qd.
Folds F1, F2 under `Auto` (pivot_abs as in `fold`): observation only, not gated (a fold is a double root).
Octo-double smoke: K-B `closed_form` and `crossings` under `Auto` (as the existing smoke runs K-B on `Project`).

## Design: 5. Pass rules, written before the runs

Rule A (acceptance 1). Under `Branch::AUTO`, in f64, dd and qd: all 27 `closed_form` cells (9 branches x 3 lanes) and all
21 `crossings` cells (7 branches x 3 lanes) are met, including the recorded 9 and 6. Gated.

Rule B (acceptance 2). For each of Q-A, Q-A-free, E-up, E-up-free, E-down, E-down-free, in each lane:
`|steps(Auto) - steps(Conserve)| <= 0.05 steps(Conserve)`, both walks `Stop::End`. Gated. Also printed: steps of `Project`,
`corrections` of `Auto` (observation: expected 0 on Q-A and E-up).

Rule C (acceptance 3, control). `Auto { threshold: 1e-3 }` ("too low": 1e-3 sqrt(eps) of the scale) fails K-B. Its
declared fire set, per lane (f64, dd, qd identical): `closed_form` of K-B, R-B and R-D fail, `crossings` of K-B and R-B fail,
and every other `closed_form` and `crossings` cell of rule A is met. That is `recorded()`'s set. A deviation (a recorded cell met, or an
unrecorded one failing) is reported, not smoothed over.

Rule D (digests). Existing pinned digests unchanged (the existing tests, unedited, pass on all three backends).
`digest(Auto{0}) == digest(Conserve)` and `!= digest(Project)`; `digest(Auto{INF}) == digest(Project)` and `!= digest(Conserve)`
on the `all_cells` cells (base and full digests, lanes f64, dd, qd). `digest(Auto default)` is pinned per lane and equal on the
three x86_64 backends.

Rule S. K-B under `Auto` with N scaled by 2^-100 and 2^+100 is bit-identical (end state parts, steps, crossings, `corrections`)
to the unscaled walk, in each lane. Control (`mutate` feature, new `ImplicitControl::AutoAbsolute`: the reference is 1, not
the running maximum): the unscaled K-B and the 2^-100 K-B must then differ in `corrections` (declared fire: both f64, dd, qd; the
2^-100 walk corrects every step, `corrections == steps`).

Rule X (report only, the open question of #190). For Q-B, K-A, K-C, R-A, R-C (the double roots that `Conserve` meets) in
each lane: the `corrections` under `Auto`, whether `Auto`'s end state and crossings equal `Conserve`'s and `Project`'s bit for bit,
and the smallest `|A0| / (sqrt(eps) a0_ref)` over the step starts of the `Conserve` walk (the closest approach, in the threshold's
unit; from a loop of `form`, `planned`, `advance` in the test, public API). Not gated; the answer is the table.

Threshold grid (report only, tuning is not done from it): threshold in {1e-3, 1, 1e1, 1e2, 1e3, 1e4, 1e6, 1e9, INF}; per lane the
number of the 27 closed-form and 21 crossing cells met, and the worst step-count deviation of rule B. The default's row is rule A and B.

## Design: 6. Controls, each with its declared fire set

| id | mutation | must fail | must not fail |
|---|---|---|---|
| C1 | `Auto{1e-3}` (threshold too low) | rule A on the recorded set: K-B, R-B, R-D closed form; K-B, R-B crossings; all 3 lanes | the other 18 closed-form and 15 crossing cells |
| C2 | `Auto{0}` against `Project`'s digests | `digest == Project's` fails (they differ) | `== Conserve's` holds |
| C3 | `Auto{INF}` against `Conserve`'s digests | `digest == Conserve's` fails | `== Project's` holds |
| C4 | the `Auto` arm of rule B with `h_scale = 0.5` | rule B on all six cases, all lanes (steps about double) | the `Conserve` arm |
| C5 | `ImplicitControl::AutoAbsolute` (feature `mutate`) | rule S (corrections differ) on f64, dd, qd | the unscaled `Auto` rule A cells at this control are not claimed |
| C6 | the existing controls of `closed_form` (`WrongStart`, `SwitchMid`, `WrongForm`) run on `Auto` K-A | `closed_form` fails for each | |

`--mutate=` of the repository's convention is the cargo feature `mutate` here; the C1-C4 and C6 controls need no hook (they are
test cases that assert the failure), C5 needs the feature. `src/control.rs` gets one variant (`AutoAbsolute`); the #265 branch
(table scaled coefficients) does not otherwise share that edit.

## Design: 7. Files touched

`src/implicit.rs` (the variant, the rule, `corrections`, docs), `src/control.rs` (one variant of `ImplicitControl`),
`tests/implicit.rs` (new tests appended, nothing existing edited), `README.md` (the implicit section only). Not touched:
`src/table.rs`, `tests/table.rs`, the README's table section.

## Design: 8. Runs, backends, gates

`cargo test --release --features mutate -j 4 --test implicit` on: default, `--features portable`, and
`RUSTFLAGS="-C target-feature=+avx2,+fma"`; `cargo fmt` at width 120; `cargo clippy --all-targets --features mutate -- -D
warnings` and with `portable,mutate`. aarch64 (NEON) is not available on this machine: the coordinator runs it. rustc 1.99.1
here, 1.100 on CI.

## Amendment A1 (after run 1, before any run of the new rule)


Date: 2026-12-25 19:45 UTC. Run 1 (raw: `run1_auto_default.log`, `dev_trace_kb.log`) is kept; DESIGN.md is not edited.

### What run 1 showed (rule: Project where |A0| <= threshold sqrt(eps) a0_ref, default 1e3)

- Rule A is NOT MET at the default in all three lanes. f64: K-B, R-B, R-D end `Stop::End` with error 3.5, 3.5, 5e-14 against bar 1.1e-10
  (K-B and R-B follow the other root past x = sqrt 3; R-D's `n_rel_max` is 1.8e-6), and K-B, R-B lose a crossing. dd and qd: K-B, R-B, R-D
  end `Tiny` (dd 33, 32, 49 steps; qd 26, 25, 32). Grid (cells met of 9 closed-form and 7 crossing): dd and qd 6/9 and 5/7 at every finite
  threshold from 1e-3 to 1e9; f64 6/9 and 5/7 except 1e4 (7/9, 6/7) and 1e9 (9/9, 7/7, where it is `Project` throughout).
- The control of rule C behaved as declared in all lanes (`auto_low_threshold_*` passed): the check can fail.
- Rule B: Q-A and E-up equal `Conserve` (0 corrections), step counts equal. The case E-down (y = exp(-x), (y'' - y)(y'' - 2y)) is not a planted
  truth: `Conserve` and `Project` both miss the closed form by 1e18 to 1e23 (f64), because y'' = y has the partner mode exp(x) that rounding excites,
  amplified by exp(2x). It is dropped, with the log kept, and replaced (below). Per the design's own wording ("or the case is dropped and reported").
- Rule S passed in f64 and dd and failed in qd (a bit difference between N and N times 2^+-100); not explained yet, see Q1 below.
- Octo-double K-B under `Auto` ended `NonFinite` after 11 steps; not explained yet, see Q2 below.

### Cause (dev_trace_kb.log, K-B, the crossing at x = sqrt 3)

`Project` from x = 1.5 takes one step of 0.2585 to 1.7585, over the crossing 0.232 away; |A0| / a0_ref is 0.033 at that start. `Conserve` takes
0.2224 from there (N held at eps puts a singular pair of the branch next to the crossing, so the series radius is about the distance), then every
step is 0.95 of the distance to the crossing, to `Tiny`. Any rule on |A0| against a size from the walk acts at |A0| / a0_ref <= 1.5e-5 (f64) and
far lower in dd and qd, when only steps of conserved N remain; by then (f64) the walk is within sqrt(eps) of the crossing, where a Newton correction
of a rounded N cannot say which of the two roots the state is on. The correction has to come before the step that would reach the zero.
This is the issue's own wording ("Project for a step that approaches a zero of A0"); the |A0| threshold of the issue's first sentence cannot see it.

### The rule (replaces sections 1, 2 and 3 of the design where they differ)

```rust
Auto { reach: f64 }   // Branch::AUTO = Auto { reach: 4.0 }, fixed here before the run
```

`form` forms the series from the uncorrected state (as `Conserve`). Under `Auto`, if A0 != 0: with `hs` the planned step in the step variable
(`planned() / l`) and `a0 + a1 s + a2 s^2` A0's series in the step (`a0_series(2)`, scaled by its largest coefficient in `f64`), the step approaches
a zero when the quadratic has a real root `s_r` ahead, `0 < dir * s_r <= reach * hs`, `dir` the direction of the walk. Then y'' is corrected once
(`y'' -= N / A0`, as `Project`), and the series is formed again from the corrected state. `dir` is set by `run` from `x1` and by `advance` from its
target (a caller that steps by hand: forward until the first `advance`). Unit: planned steps of the walk (scale-free, lane-free, no eps).
No hysteresis. `reach` NaN or negative panics; `reach = 0` is `Conserve` bit for bit (no root has `0 < s_r <= 0`); `INFINITY` corrects wherever the
quadratic has a root ahead.
Cost: the test is O(1) in the order (`a0_series(2)` and a quadratic); a step that triggers pays a second `form` (the Taylor recursion, O(kt^2)) and the
correction, so it costs about twice a `Project` step; every other step costs a `Conserve` step. `WalkOut::corrections` counts the triggered starts.
`AUTO_THRESHOLD`, `a0_ref` and `AutoAbsolute` of the design are dropped.

### Pass rules (changes only)

- A: unchanged (27 closed-form, 21 crossing cells, at `Branch::AUTO`). B: the six cases become Q-A, E-up and the stable decay D, each with hmax 0.3 and
  uncapped; D is N = (y'' + 3y' + 2y)(y'' + 3y' + 3y) on y = exp(-x) to x = 40 (the roots meet only where y = 0; every solution of y'' + 3y' + 2y = 0
  decays, so the closed form is a stable truth; |A0| = y falls by 4e-18). Both must also end within bar, or D is dropped and reported.
  Added (declared): `corrections == 0` for Auto on Q-A, E-up, D in every lane (there is no zero of A0 ahead); a deviation is reported.
- C: `Auto { reach: 1e-3 }` ("too low": a zero within 1e-3 of a planned step ahead; the steps stop short of it). Declared fire set unchanged:
  K-B, R-B, R-D closed form; K-B, R-B crossings; all three lanes; nothing else.
- D (digests): `Auto { 0 }` has `Conserve`'s digests and not `Project`'s. The `INFINITY` identity is dropped. `AUTO`'s digests pinned per lane.
- S: K-B with N times 2^-540, 2^-100, 2^100, 2^520 is bit for bit the unscaled `AUTO` walk, in each lane (the roots of the quadratic are scale-free).
  Control (feature `mutate`, `ImplicitControl::AutoRawQuad`: the quadratic formed from the unscaled `f64` coefficients, `a1^2 - 4 a0 a2`): declared to differ
  from the unscaled walk at 2^520 (a1^2 overflows) and at 2^-540 (a1^2 flushes to zero), and to be identical at 2^+-100, in each lane.
- C5 (feature `mutate`, `ImplicitControl::AutoNoReform`): the correction applied and the series not formed again (the correction is lost to the walk).
  Declared fire set: the same as C (K-B, R-B, R-D closed form; K-B, R-B crossings; f64, dd, qd).
- X: as before (corrections, bits against `Conserve` and `Project`), with the smallest `D / h` of `Conserve`'s starts, D the distance to the nearest
  zero of A0 ahead in the quadratic and h the planned step, in place of the |A0| ratio.
- Grid (report only): reach in {1e-3, 0.5, 1, 2, 4, 8, 16, 64, INFINITY}.
- Q1, Q2 (the qd bit difference of rule S; the octo-double `NonFinite`): each is traced to a cause before the pass or fail of anything depending on it is stated.

## Amendment A2 (after run 2, before run 3)


Run 2 (raw: `run2_auto_default.log`) is the first run of the `Auto { reach }` rule of A1, default `reach` 4. It showed:

- Rule A met in f64, dd and qd (27 closed-form and 21 crossing cells); the control of rule C fired exactly as declared in all lanes; rule S met at
  2^-540, 2^-100, 2^100, 2^520 in all lanes, and `AutoRawQuad` differs at 2^520 and 2^-540 only, as declared; `AutoNoReform` fails exactly the declared set.
- The pinned digests of `AUTO` were still the placeholder 0 (their test fails on purpose and prints the digests); they are pinned in run 3 from the
  values of the three x86_64 backends if those agree.
- Rule B failed on the decay case D to x = 40 in every lane: `Conserve` itself is 2.4e9 (f64), 2.2e-1 (dd), 1.3e-29 (qd) from the closed form, `Auto` the
  same bit for bit (0 corrections, no zero of A0 ahead), `Project` within bar (1.3e-14, 3.8e-31, 3.4e-63). N is conserved at the rounding of the start while the terms of N
  fall by exp(-80), so the conserved residual overtakes them: `Conserve`'s own limit ("N small against the terms"), which `Auto` inherits. The design said a case that
  `Conserve` misses is dropped and reported. A2: D is gated to x = 5 (y = 6.7e-3, residual / terms about 2.5e-12 in f64; both with hmax 0.3 and uncapped), and D to x = 40
  is a reported observation (`auto_decay_long`): `Project` must be within bar (planted truth for it); the errors of `Conserve` and `Auto` are printed and not gated.
  This is a finding for the report (a trigger on the drift of N is a follow-up), not a pass.
- Reported with no gate: `Auto` corrects at Q-B in 9 of its 15 to 17 starts, K-A 1, K-C 2, R-A 1, R-C 2 (the grid shows `reach` 4 inside a window 2 to 8 where all of rule A is met and
  the rule B deviations are 0 outside D-40); Q-B takes one step more than `Conserve` in dd and qd (17 against 16, +6.3 %), and Q-B has a double root, so rule B does not cover it.
  Cause to test: the quadratic of A0 is a truncation, and after a maximum of A0 (Q-B: `(x^2 - 1) exp(-x^2/2)` past its peak) a concave quadratic has a root ahead that A0 does not.
  Not changed in this amendment (the default and the rule stay as run 2 ran them).
- Q1 (the qd bit difference of rule S under the first rule) and Q2 (the octo-double `NonFinite`) were observed under the first rule only; under the A1 rule neither occurs
  (rule S met in qd, `auto_octo_double` met). They are not explained and the first rule is dropped; reported as such.

Run 3 = the same tests with D at x = 5 for rule B, the pins set, and `auto_decay_long`.

## Amendment A3 (before the run that tests it)


Date: 2026-12-25 20:22 UTC. Question left open by #190 and by rule X: why `Conserve` meets Q-B, K-A, K-C, R-A, R-C although each crosses a double root.
Run 2 and the final default run show the closest approach of `Conserve`'s step starts to a zero of A0 in |A0| / (largest |A0| so far): f64 K-A 0.48,
K-C 0.058, R-A 1.0, R-C 0.080, Q-B 0.023 (dd and qd similar), against 1e-11 for K-B and R-B, which stall. The K-B trace (dev_trace_kb.log) shows the crossing at
x = 1 taken by one step from 0.8 (h 0.2128, distance 0.2), and the stall at x = sqrt 3 after a step that fell short of the crossing (h 0.2224, distance 0.2321).

Hypothesis, to be tested by `auto_open_question_steps` (report only, no gate): under `Conserve`, a crossing is passed when the planned step from a start
before it is at least the distance to it (h / D >= 1); the walk stalls where the planned step is shorter than the distance (h / D < 1), because the next steps
then shrink geometrically. Declared prediction, per lane: for each crossing of Q-B, K-A, K-C, R-A, R-C and the crossing at x = 1 of K-B and R-B, the step that contains it has h / D >= 1,
with D the distance from that step's start; for the crossing at x = sqrt 3 of K-B and R-B the last start before the walk ends has h / D < 1. A deviation is reported.
The status of the claim is **numerical evidence** for these cases, not a proof, and it does not say why the planner's h / D falls on one side.

## Results

All numbers are **numerical evidence**, from the logs of `raw/I356-negative-mass-sprite2/` (the whole suite, `final_default_full.log`,
`final_portable_full.log`, `final_avx2_full.log`, and `final2_*` for the file with the last test added). Machine: sprite2, x86_64, rustc 1.99.1,
`nice -n 10`, `-j 4`. aarch64 was not run.

### The answer

`Branch::Auto { reach }` (default `Branch::AUTO`, `reach` 4 planned steps) meets rule A in f64, dd and qd: all 27 closed-form and 21 crossing cells, among them the 9 and
6 that `Conserve` records NOT MET. The rule in the issue's wording, Project at `|A0|` below a threshold, did not: run 1 (kept) met 6 of 9 closed-form cells in dd and qd at every
threshold from 1e-3 to 1e9. A `Conserve` step that falls short of a crossing is followed by steps that shrink to `Tiny`, so the correction must come one step before the
step that would reach the zero, while `|A0|` is still about 3 % of its largest value (K-B at x = 1.5: 0.033). The rule that worked looks ahead along A0's series in the planned step.

### Acceptance

| criterion | result |
|---|---|
| K-B, R-B, R-D (9 cells) and the crossings of K-B, R-B (6) met in every lane | MET. 27 of 27 closed-form and 21 of 21 crossing cells at `Branch::AUTO`. Worst error against bar: f64 3.8e-14 (1.1e-10), dd 4.7e-30 (1.2e-26), qd 8.8e-62 (1.5e-58); worst crossing position error 2.0e-14, 3.3e-30, 5.4e-62; worst `n_rel_max` 5.9e-14, 3.3e-29, 1.5e-60 (R-D) |
| steps within 5 % of `Conserve`'s on the branches without a double root | MET, and trivially: Q-A, E-up and D (to x = 5), each with hmax 0.3 and uncapped, are 17 gated cases with 0 corrections and the same steps (+0.00 %), and bits equal `Conserve`'s for Q-A; 1 case dropped (dd, D uncapped: `Conserve` itself misses the closed form, 4.9e-26 against 1.2e-26) |
| a threshold set too low fails K-B | MET. `Auto { reach: 1e-3 }` fails K-B, R-B, R-D `closed_form` and K-B, R-B `crossings` in all three lanes: 5 cells per lane, the declared set, 48 cells and 0 deviations |

### Controls (declared before they ran; each fire set observed equal)

| control | declared fire set | observed |
|---|---|---|
| C1 `Auto { reach: 1e-3 }` | `recorded()`'s 5 cells per lane, none other | equal in f64, dd, qd (48 cells) |
| C2 `Auto { reach: 0 }` against `Project`'s digests | digests equal `Conserve`'s, differ from `Project`'s | equal, differ (3 lanes) |
| C4 `Auto` with `h_scale` 0.5 on rule B | fails every case | 17 of 17 (1 dropped) |
| C5 `AutoNoReform` (correction lost) | the C1 set | equal (48 cells) |
| C6 `WrongStart`, `SwitchMid`, `WrongForm` on `Auto` K-A (dd) | each fails `closed_form` | each fails |
| `AutoRawQuad`, rule S | differs at 2^520 and 2^-540, equal at 2^-100 and 2^100 | as declared in f64, dd, qd (12 of 12) |
| rule S itself | `Auto` K-B bits equal the unscaled walk at 2^-540, -100, 100, 520 | equal (12 of 12) |

### Bits

The 36 tests of af6bc68 pass unedited apart from one added match arm (`declared`), with their pinned digests (`DIGEST`, which were printed on aarch64 NEON):
`Project` and `Conserve` keep their bits on x86_64 default, `portable` and `+avx2,+fma`. The digests of `AUTO` (new) are equal on the three builds:
f64 `82760bdc8ad8fd79 9b52397bd0948894`, dd `eac3efdd0c5149a6 3f3887e34d74c29f`, qd `28c74f1ffae6bc95 760d92a146403304`.

### What each branch does under `Auto` (final_default_full.log; recursions = steps + corrections, `Project` = steps)

| lane | branch | `Conserve` steps | `Project` steps | `Auto` steps | `Auto` corrections | `Auto` recursions |
|---|---|---|---|---|---|---|
| f64 | Q-B | 16 | 15 | 15 | 9 | 24 |
| f64 | K-A | 14 | 14 | 14 | 1 | 15 |
| f64 | K-B | 33 (Tiny) | 17 | 17 | 10 | 27 |
| f64 | K-C | 17 | 17 | 17 | 2 | 19 |
| f64 | R-A | 14 | 14 | 14 | 1 | 15 |
| f64 | R-B | 115 (Tiny) | 15 | 17 | 10 | 27 |
| f64 | R-C | 17 | 17 | 17 | 2 | 19 |
| f64 | R-D | 92 | 23 | 25 | 11 | 36 |
| dd | Q-B | 16 | 16 | 17 | 9 | 26 |
| dd | K-B | 33 (Tiny) | 18 | 19 | 10 | 29 |
| qd | Q-B | 16 | 17 | 17 | 9 | 26 |
| qd | K-B | 26 (Tiny) | 19 | 20 | 10 | 30 |

(All 27 rows are in the report's source log; Q-A has 0 corrections in every lane.)

### The open question of #190: Q-B, K-A, K-C, R-A, R-C

`Auto` changes them: it corrects 9 (Q-B), 1, 2, 1, 2 starts, and they stay met. In f64 and qd K-A the bits of `Auto` equal `Conserve`'s, so its one correction changed nothing.
Why `Conserve` meets them (A3, `crossing_steps`, report only, equal on the three builds): the step from x = 0.8 that contains the crossing is 1.05 to 1.32 times the distance to it
(h / D) in every lane for the crossings at x = 1 and 0.8483, so it is taken in one step; K-B's and R-B's crossing at sqrt 3 is approached from x = 1.5, the step from there is shorter than
the distance, and the walk stalls (last start h / D 0.50, 0.50, 0.70, 0.69 in dd and qd). **Deviation from the declared prediction**: f64 R-B reached the avoided region (D 7e-8) and then
passed with h / D 1.106; f64 K-B stalled at D 8.5e-8 with h / D 0.000 (its planned step 3e-14).
This is evidence for these walks (checkpoints 0.5, 1.5, hmax 0.3), not an account of when the planner falls on either side of 1.

### Grid (report only; the default was not changed after a run)

| reach | closed-form met (of 9) | crossings met (of 7) | worst step deviation, rule B |
|---|---|---|---|
| 1e-3 | 6 | 5 | 0.00 % |
| 0.5 | 6 | 5 | 0.00 % |
| 1 | 8 | 7 | 0.00 % |
| 2, 4, 8, 16, 64, INF | 9 | 7 | 0.00 % |

Identical in f64, dd and qd. The planted set puts the lower edge of the window between 1 and 2 and says nothing about an upper edge; the cost side (corrections at Q-B)
is not measured against `reach`.

### What did not go as planned

1. The first rule (threshold on `|A0|`) failed rule A (A1). Kept as run 1.
2. The decay case E-down was not planted truth (A1); its replacement D to x = 40 is missed by `Conserve` and `Auto` (f64 2.4e9 from the closed form, dd 2.2e-1 and `Tiny`, qd 1.3e-29)
   while `Project` is within bar except 1.8e-26 against 1.2e-26 in dd uncapped (A2). The gated D ends at x = 5. `Auto` inherits `Conserve`'s limit.
3. In rule B a case where `Conserve` misses the closed form is dropped and printed: one (dd, D to 5, uncapped).
4. `Auto` costs more recursions than `Project` on every branch with a double root (K-B 27, 29, 30 against 17, 18, 19), and more than `Conserve` on Q-B (24 to 26 against 16): the second
   recursion of a triggered step, and triggers from the truncation of A0's quadratic past a maximum (Q-B), not from a zero. dd and qd Q-B take one step more than `Conserve` (+6.3 %).
5. Folds: F1 `Auto` equals `Conserve` in every lane, so the recorded f64 drift stays; F2 `Auto` equals `Project` in f64 and `Conserve` in dd and qd.
6. Q1, Q2 (a bit difference under rule S in qd, and an octo-double `NonFinite`, both only under the first rule): not explained; the first rule is dropped.
7. The 5 % rule is met trivially because `Auto` never corrects where A0 has no zero ahead; it does not constrain the rule where it matters.
8. A2 said the digest pins would be set in run 3; they were set after run 4 (`run4_digests_*`, equal on the three builds), because run 3 still had the placeholders.
