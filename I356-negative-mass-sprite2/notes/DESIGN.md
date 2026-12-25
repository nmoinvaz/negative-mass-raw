# Design: `Branch::Auto` for multishoot's `implicit` module (issue #356)

Written before any edit of `src/` and before any run of record. Status words as in AGENTS.md. Every number the runs
produce is **numerical evidence**; the bit-for-bit statements are checked by pinned digests.

## 0. Premise, checked on af6bc68 (release 12.0.0)

- `src/implicit.rs` has `enum Branch { Project, Conserve }` (derives `Clone, Copy, Debug, PartialEq, Eq`), the default of
  `WalkOpts::new` is `Project`, and `form()` is the only place that reads it (the correction `y'' -= N / A0` and the
  `n_post` statistic). There is no `Auto`.
- `tests/implicit.rs` `recorded(br, mode)` (line 908) is `mode == Conserve && br in {K-B, R-B, R-D}`; `closed_form_lane`
  and `crossings_lane` print those cells as "(recorded, not gated)". The crossing list has K-B and R-B (2 each), so
  the recorded set is 9 closed-form cells (3 branches x f64, dd, qd) and 6 crossing cells (K-B, R-B x 3 lanes).
- #190's note, "NOT MET (2)", says Q-B, K-A, K-C, R-A and R-C cross a double root too and are met under `Conserve`,
  unexplained. This work measures whether `Auto` changes them (section 6, check X).

## 1. The variant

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

## 2. Switch rule at a step, hysteresis, cost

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

## 3. The bit-for-bit promise

- `Project` and `Conserve` keep their bits: their code paths in `form` reduce to the same arithmetic in the same order.
  The pinned `DIGEST` of f64, dd, qd and od in `tests/implicit.rs` (`all_cells()` has all nine branches in both modes, plus
  both folds) stay unchanged, and no existing test is edited. Step counts are in the digests.
- `Auto { threshold: 0 }` is `Conserve` bit for bit (`|A0| <= 0` only at `A0 = 0`, where the correction is skipped), and
  `Auto { threshold: INFINITY }` is `Project` bit for bit. Both are checked by digest equality (controls C2, C3).
- `Auto` itself is pinned by a new digest per lane (taken on this x86_64 sprite, to be compared on aarch64 by the
  coordinator) and compared bitwise across default, `portable` and `+avx2,+fma`.

## 4. Planted cases (same code path as the real problems: `Walker::run` on closed forms)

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

## 5. Pass rules, written before the runs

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

## 6. Controls, each with its declared fire set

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

## 7. Files touched

`src/implicit.rs` (the variant, the rule, `corrections`, docs), `src/control.rs` (one variant of `ImplicitControl`),
`tests/implicit.rs` (new tests appended, nothing existing edited), `README.md` (the implicit section only). Not touched:
`src/table.rs`, `tests/table.rs`, the README's table section.

## 8. Runs, backends, gates

`cargo test --release --features mutate -j 4 --test implicit` on: default, `--features portable`, and
`RUSTFLAGS="-C target-feature=+avx2,+fma"`; `cargo fmt` at width 120; `cargo clippy --all-targets --features mutate -- -D
warnings` and with `portable,mutate`. aarch64 (NEON) is not available on this machine: the coordinator runs it. rustc 1.99.1
here, 1.100 on CI.
