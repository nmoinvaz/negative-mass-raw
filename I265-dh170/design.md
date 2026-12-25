# #265 design for review: scaled coefficients so a table stall is found past f64's range

Machine dh170-fedora. Library: multishoot main af6bc68 (12.0.0), clone `~/Source/negative-mass-i265-libs/multishoot`, branch
`feat/table-scaled-coefficients`. No library code is written yet.

**Answer.** The overflow happens in the source, before the table reads a coefficient, so storing scaled coefficients alone cannot
help; the source has to form the series in a scaled variable `s = (x - x0) / 2^q` and the table has to choose and store `q`. The table's
rule is invariant under that scaling bit for bit, so a source that opts in gets the same step list as the exact-arithmetic prototype
(PG: Stall after 998 steps in dd and 1050 in qd, at 5 - x = 1.3323e-14). Existing sources do not change a bit.

## 1. Premise check (main af6bc68, `premise/`)

Criteria P1 to P4 are in README.md and were written before the runs.

| lane | nb, tail | table on main | 5 - x | f64::MAX^(-1/nb) | steps before | prototype `proto_table.py` (90-digit decimal) |
|---|---|---|---|---|---|---|
| f64 | 20, 1e-13 | `Stall` at 4.99999999999999112 | 8.882e-15 | 3.866e-16 | 707 | Stall at the same x, 707 steps |
| dd | 30, 1e-25 | `NotFinite` f 0, k 29 | 5.265e-11 | 5.307e-11 | 755 | Stall at 4.99999999999998667732, 998 steps |
| qd | 60, 1e-55 | `NotFinite` f 0, k 59 | 7.130e-6 | 7.285e-6 | 423 | Stall at 4.99999999999998667732, 1050 steps |

- **P1 holds** (f64 stalls at 8.9e-15, within 1e-9). **P2 holds**: dd and qd return `NotFinite` at order nb - 1, at 0.992 and 0.979
  of the formula's distance.
- **P3 holds**: the source called alone at the x of each error is non-finite from order nb - 1 (29 in dd, 59 in qd), the largest
  finite one being 1e298 (dd) and 1e303.7 (qd). Every part of the failing coefficient is finite or infinite together: no coefficient
  was partly non-finite at any distance probed (`premise/probe_af6bc68.log`, 1e-4 to 1e-17), so the `to_f64().is_finite()` test of
  `build` sees every overflow of PG.
- **P4 holds**: the prototype stalls within 1e-9 of the pole in every lane.
- Resuming at the failing start with a source that forms `c_k l^k` (l = 2^-40 in dd, 2^-30 in qd; `premise/probe_resume.log`): the
  scaled coefficients equal the plain ones times `l^k` at 30 of 30 (dd) and 60 of 60 (qd) orders at the last finite start; the table then
  stalls at 4.99999999999998668 in both lanes, 998 steps in all in dd (755 plain + 243 scaled) and 1050 in qd (423 + 627), equal to the
  prototype's counts and x.
- The rule is covariant under exact power-of-two scaling of x: pole at 15 in dd, l = 2^-9 and 2^9: 33 steps, start, end and width all equal
  the plain ones times l, bit for bit (`probe_scaled_variable.log`). A fixed l cannot serve a path: l = 2^-40 gave 1 step instead of 33
  (the coefficients underflow, silently), l = 2^40 `NotFinite` at x = 0.

## 2. Where the overflow happens

`tests/table.rs` `Func::Pole5` forms `out[0] = 1/d; out[k+1] = -out[k]/d` in the lane, so the source's own output is `d^-(k+1)`
and overflows in the source. `Table::build` then tests `v.to_f64().is_finite()` and returns `NotFinite`. A multidouble's parts share f64's
range, so no lane type holds the coefficient, and scaling after the source has produced it is too late. The source must form
`c_k 2^(qk)` itself, with no intermediate past the result: `(out[k] * l) / d` works, `(out[k] / d) * l` overflows first (qd probe,
`probe_scaled_variable.log`, last line). That order also keeps the result bit for bit the plain one times `2^(qk)`, because
division in a multidouble commutes with exact power-of-two scaling.

## 3. The change

### 3.1 API (additions only; no field is added to `Opts` or `Error`, so no exhaustive match or struct literal breaks)

```rust
pub trait SeriesSource<T: Real> {
    fn functions(&self) -> usize;
    fn series(&self, x0: f64, dir: f64, nb: usize, out: &mut [T]) -> f64;
    /// Opt-in. The same series in s = (x - x0) / 2^q: out[f * nb + k] = c_k 2^(q k). Returns the same `valid_to`.
    /// `None` (the default): the source does not scale.
    fn series_scaled(&self, x0: f64, dir: f64, nb: usize, q: i32, out: &mut [T]) -> Option<f64> { None }
}
impl<T: Real> Table<T> {
    pub fn scale(&self, i: usize) -> i32;                                   // q of step i, 0 unless the step was scaled
    pub fn shifted_scaled(&self, x0: f64, f: usize, kj: usize, out: &mut [T]) -> i32;   // jets in s about x0, returns q
}
```

The default method follows `JetSource::limit`'s precedent (#138): a defaulted method, so a source that does not override it keeps its
bits. The module is 12.0.0 and this PR changes no version.

### 3.2 Build

1. Call `series` as today. If every coefficient is finite, nothing else changes: the step is built and stored exactly as on main, with
   `q = 0`.
2. If one is not finite and `series_scaled` is not overridden (`None`), return `NotFinite` from this plain attempt, as on main.
3. Otherwise retry with a `q` the table picks: `ilog2` of the previous step's width, or on the first step of `limit`; while the result is
   not finite, lower `q` by `W = max(1, 512 / nb)` (a rung moves the order nb - 1 coefficient by 2^-512, so a series that overflowed by less
   than that comes back in range) down to a floor of -1000, then return `NotFinite` from the last attempt.
4. On a scaled step the rule runs on the scaled coefficients with `limit / 2^q` as its cap and the width is `w = w_hat 2^q`. Both scalings
   are exact. `passes(h)` is invariant under `h -> h 2^-q` with `c_k -> c_k 2^(qk)` and `atol` is in the function's units, so the step
   list does not depend on `q` wherever no coefficient leaves range; `q` only decides whether the source's output is finite and accurate.
5. Store `q` per step in a private `Vec<i32>`; `Table::map` copies it.

### 3.3 Lookup

`shifted_scaled` shifts the stored coefficients by `delta 2^-q` in the lane (the shift is homogeneous: `c'_m 2^(qm) = sum C(k,m) c_k 2^(qk) (delta 2^-q)^(k-m)`), so
the result is the jets in `s` about `x0` with the same `q`. `shifted` on a step with `q = 0` is untouched. On a step with `q != 0` it
multiplies back by `2^(-qm)` (in two halves, as `scale2` does, so a power of 2^1160 does not saturate) and, if any coefficient is not finite, panics
naming `shifted_scaled` (a panic is in character: it already asserts on its arguments, and the alternative is returning infinities
to a stepper). `TableJets::jets` goes through `shifted`, so a plane built on a table with a scaled step panics at that step; the plane's
own recursion overflows near a pole too, which is out of scope (section 6).

### 3.4 Documentation

The first bullet of `# Limits` in `src/table.rs` and the README section state: a source that does not opt in is limited to
`f64::MAX^(-1/nb)` times the function's scale (5.3e-11 at nb 30 and 7.3e-6 at nb 60; the doc's 5.6e-11 and 7.4e-6 are off by 5.5% and
1.6%, see section 7); an opted-in source reaches `Stall`.

## 4. What stays bit for bit

- Every source that does not override `series_scaled`: `series` is called with the same arguments in the same order, no other call is made, `q = 0` is stored, the rule sees
  the same coefficients and cap, and `shifted` takes the same path. Checked by the 21 `DIGESTS` entries of `tests/table.rs` (cases PA to PF, PP and PS, in f64, dd and qd; FNV-1a
  over step points, widths and every coefficient part) and by the C3 step lists (`tests/table_steps.in`), all unchanged, none "explained".
- #256's plane digests, `ph_uncapped_digest_f64/dd/qd` in `tests/table.rs`: f64 `ced1c61be47262de` (86 steps) through both routes;
  dd `e00b4ed3f3c78276` (90) and `0d1beb3e29f708bc` (91) through `TableJets`; qd `96c9a0ca84fa7d58` (95) and `cebdf13dd442dce5` (98).
- A source that opts in but whose plain series is finite everywhere (the policy of step 1 above): the same digests as without the opt-in.
  Tested by running the `DIGESTS` cases through an opted-in wrapper whose `series_scaled` is never called (it panics if it is).
- `pole_on_the_path_wide_lanes_recorded` and `pole_off_the_path_and_nan` stay as they are: an unopted PG still returns `NotFinite` at
  5 - x = 5.265e-11 (dd) and 7.130e-6 (qd); the NaN source still gives `NotFinite{f:2,k:7}`.

## 5. Tests, planted truth, C5, control (criteria fixed before the runs)

| id | test | planted truth | passes if | fails if (control, feature `mutate`) |
|---|---|---|---|---|
| T1 | C5 as worded: PG on [0, 10] through an opted-in source, f64, dd, qd | a pole at 5, residue 1; the exact-decimal prototype | `Err(Stall{x})` with 0 < 5 - x < 1e-9 in all three lanes, and x equal to the prototype's bit for bit (4.99999999999999111821580299874767661094665527343750 in f64, 4.99999999999998667732370449812151491641998291015625 in dd and qd), and the number of source calls before the Stall 707 (f64), 998 (dd), 1050 (qd), plus the one that stalls | `TableControl::NoExponent` (the rule reads the scaled coefficients as unscaled and `q` is stored as 0): the table steps over or past the pole, so `Err(Stall)` within 1e-9 is not returned in dd and qd; the test asserts that it fails there |
| T2 | the lookup on a scaled step: dd and qd, `shifted_scaled` at x0 = 5 - 1e-12, 5 - 3e-14, kj = nb | `c_k(x0) 2^(qk) = -(2^q/\|d\|)^k / \|d\|`, d = x0 - 5, formed in the next wider lane (qd for dd) | every order's relative error at most 1e-27 (dd) and 1e-56 (qd), `q` equal to `Table::scale(i)`, and `shifted` on the same step panics where its unscaled coefficients overflow | `ShiftNoExponent` (the lookup shifts by `delta`, not `delta 2^-q`): error far above the bound |
| T3 | the rule's covariance: pole at 15 on [0, 10] scaled by 2^e, e = -12, -9, 9, 12, plain source, dd | the plain table's step list | start, end and width times 2^e equal bit for bit | none (it pins the property the design rests on; mutating the rule is `Unscaled`'s job) |
| T4 | an opted-in source with a finite plain series gives the plain digests (the `DIGESTS` cases) | the existing `DIGESTS` | all equal | a wrapper that always takes the scaled path changes the digests of the cases whose scaled and plain values differ (it must), which shows T4 can fail |
| T5 | the first step starts past the overflow distance: PG dd from 5 - 1e-12 and qd from 5 - 1e-9 | the prototype's Stall x | `Err(Stall)` at the same x as T1 | `NoExponent` |
| T6 | the ladder: PG qd from 5 - 1e-14 (the first guess from `limit` = 5 is far too large) | the same Stall x | `Err(Stall)` at the same x, at most `1000 / W` source calls on step 1 | a ladder with W = 0 (`NoLadder`) returns `NotFinite` |
| T7 | an opted-in source whose scaled output is never finite (`series_scaled` returns infinities) | none | `Err(NotFinite)` after the ladder, k and f as the last attempt | none |

Status words: T1, T3, T5, T6 are numerical evidence checked against an independent exact-arithmetic prototype; T2 is numerical evidence against a closed form in a wider lane.

C5 as worded in #192 ("`Err(Stall)` within 1e-9 of the pole in f64, dd and qd") is T1. The f64 lane needs no retry (its overflow distance 3.9e-16 is below its stall distance 8.9e-15), so the opted-in f64 build is identical to the plain one.

Run on default, `--features portable` and `RUSTFLAGS="-C target-feature=+avx2,+fma"` and compare the digests and T1's counts bit for bit
(multishoot's `CLAUDE.md`); `cargo fmt`; `cargo clippy --all-targets --features mutate -- -D warnings`, once more with `portable,mutate`.

## 6. Decisions for the coordinator

1. **API shape.** The table picks `q` and the source evaluates (3.1), not the source returning an exponent. The table's width predicts
   the scale for any source, while only a closed-form source knows its own distance to the singularity. Alternative: `series_scaled` returns
   `(valid_to, q)` and the table keeps the ladder out. A one-line change at the call; say if you want it.
2. **Trigger.** Retry only on a non-finite plain series (3.2), so an opted-in source keeps today's coefficients wherever they are finite. Alternative:
   scale always (the first `q` from the previous width), which would also catch the underflow in section 7 but gives opted-in
   tables stored values that are not today's. I recommend the retry for this PR.
3. **`shifted_scaled`.** Included, since a scaled step has no lookup otherwise (about 20 lines). `shifted` panics on a scaled step whose
   unscaled coefficients are not finite. Alternative: `shifted` returns the infinities.
4. **Consumers.** `TableJets` (hence the plane stepper) is not changed. A plane over a table with a scaled step panics at it; making the stepper work in a scaled
   variable is a separate PR.

## 7. Found on the way, not fixed in this PR

- **The table silently takes the cap step when the stored coefficients underflow** (the other side of this limit). PG with the pole at
  p = 5 x 2^100 on [0, p/2]: 1 step of width 1.67 p in f64, dd and qd, against 15, 21 and 22 steps at p = 5, which the covariance of the rule
  requires (`premise/probe_far.log`; the same for p = 5 x 2^200 to 2^900). No error is returned. `Terms::of`'s module doc says the term formation does not
  underflow where `c_k` and `h^k` are in range; the stored `c_k` is the part that is not, and `# Limits` does not list it. A
  scaled source with a table-chosen `q` fixes it only under decision 2's "scale always".
- **Documentation disagrees with the code**: the module doc's overflow distances 5.6e-11 (nb 30) and 7.4e-6 (nb 60) differ from
  `f64::MAX^(-1/nb)` = 5.307e-11 and 7.285e-6, which the test `pole_on_the_path_wide_lanes_recorded` computes. This PR corrects the
  numbers in its Limits text.
- **#192's `design.md` is stale on PG**: lines 67 and 155 give the Stall x as 4.999999999999993 (f64), 4.999999999999989 (dd) and
  4.999999999999988 (qd) after 574, 855 and 972 steps. The prototype in the same folder now gives 4.99999999999999112 (f64, 707 steps) and
  4.99999999999998668 (dd 998, qd 1050), and the library's f64 test records 4.99999999999999112, so those are design-time figures from before
  amendment A1. Not edited; the coordinator decides.

## 8. Recommended tasks (for the coordinator to file)

1. **Table: stored coefficients underflow past the cap step** (from section 7). What: a detection or a scaled path for functions whose scale is
   large (|c_k| below f64's range), and a line in `# Limits`. Acceptance: PG with the pole at 5 x 2^100 on [0, p/2] returns the same step
   count as at p = 5 (15, 21, 22) in f64, dd and qd, or returns an error; fails today (1 step). Depends on this PR's decision 2.
2. **Plane stepper in a scaled variable** (if a consumer needs the plane to reach a pole). Acceptance: the plane integrates a planted
   pole case to within 1e-12 of the pole in dd. Depends on this PR.

## 9. Cost

About half a day: `src/table.rs` (the trait method, the build retry, `scale`, `shifted_scaled`, the Limits text), `src/control.rs` (two or three `TableControl`
variants), `tests/table.rs` (T1 to T7), `README.md`. The retry runs only at a step whose plain series overflows, so the build costs one more
source call there and nothing elsewhere.
