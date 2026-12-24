# #256: cap a plane step at the jet source's limit (multishoot `JetSource::limit`)

Status: **design, written before any run of record** (saved as `~/out256/DESIGN.md` at that moment). Only a timing of the existing
`ph_qd` test on main (1.3 s) has been run. Clone `~/lib256/multishoot`, branch `feat/jet-limit` from main 46fe659 (`table` module
merged). Raw logs: `~/out256/raw/I256-negative-mass-sprite1/`. Inputs read in full: `src/plane.rs`, `src/table.rs`, `tests/table.rs`,
`tests/plane.rs`, and #192's `design.md` §4 (the reach table, Option L).

## 0. Premise check

- #192 §4 reports PH (table of `1/x`, plane at tol 100 eps, kt optimal, kj = kt, nb = kt + 12, tail eps) in 90-digit decimal
  arithmetic with `last` 2: steps past w: f64 0 of 86, dd 6 of 90 (up to 1.03 w), qd 22 of 95 (up to 1.13 w); in dd fraction 0.5 has 25
  past (1.25 w) and passes, 0.7 has 57 past (1.44 w) and fails the log-volume bar (1.0e-26 against 1.2e-27), 1.0 fails (1.0e-23).
- The merged `table::Opts::new` has `last` 4, not 2, and `tests/table.rs` PH uses it (193 table steps in qd, 186 in the note). So the
  reach is measured at both `last` 2 (the note's setting) and `last` 4 (the library's), in the lanes (not decimal): differences from the
  note are reported, not fixed.

## 1. The method

```rust
pub trait JetSource<T: Real> {
    fn pattern(&self) -> Vec<(usize, usize)>;
    fn jets(&self, x0: f64, kj: usize, out: &mut Jets<T>);
    /// The longest step from `x0` in the direction `dir` (+1 or -1) over which the jets of `jets(x0, ..)` may be
    /// used: a positive distance, infinity where the source has no limit.
    fn limit(&self, x0: f64, dir: f64) -> f64 { f64::INFINITY }
}
```

A default method: a source that does not override it is called once per step and returns infinity, so `h.min(inf)` is `h` and every
bit is the one from before. `limit` is read at the step's start, after `jets` (a source may share the lookup).

## 2. Where `advance` applies it

Per step, in this order: planner's `h = step_from_norms(..)` and its assert (`h > 0`, which catches a NaN before any `min`); then
`lim = src.limit(x0, dir)`, asserted `lim > 0` (a NaN or zero limit panics with the source's limit and x0 named); then `h = h.min(lim)`;
then the end-of-path rule on the capped `h` (`h >= rest` gives `rest`; `h > 0.6 rest` gives `0.5 rest`); then `x1`; then, for a rounded
endpoint, while `(x1 - x0) dir > lim` and `x1 != x0`, `x1` is moved one ulp inward (the table's own treatment of `hmax`).

- **Why the cap goes before the end rule.** The end rule only shortens a step, so the capped step stays within `lim`. Capped after it,
  a step to the end of the path (`h = rest`) cut to `0.99 rest` would leave a remainder of `0.01 rest`: the tiny last step the rule
  exists to prevent. The plan's own step is `min(planner, plan.hmax, lim)`; `Stats` counts what was taken.
- **Zero or tiny.** `lim` NaN, zero or negative: panic naming `lim` and x0. A positive `lim` that is below half an ulp of x0, so
  that `x0 + h == x0`: the existing panic "does not move x" (the cap never rounds a step up). A positive `lim` of one ulp moves x by
  that ulp: tested on a path of four ulps, which takes exactly four steps. `TableJets::limit` cannot produce either (below).

## 3. `TableJets::limit`

With the table step `i` holding x0 (`find`: a boundary belongs to the step that starts there), start `s`, width `w`, end `e`:
`a = (x0 - s) dir` (the signed distance along the step's direction of travel from the series' centre), `reach_room = w - a`, and
`limit = max(reach_room, |e_far - x0|)` where `e_far` is `e` for `dir` along the table's direction and `s` against it.

- Along the table's direction `a = |x0 - s|` and `limit = w - |x0 - s|`, `Table::headroom` exactly. Against it `a = -|x0 - s|` and the
  limit is `w + |x0 - s|`: the series converges out to w on both sides of its centre (the tail test reads `|c_k| h^k`).
- **Inside a step** (start, middle): the headroom, at least `(1 - fraction) w` where the step is `fraction w` long (so at least
  0.7 w at 0.3), a step from the start of a table step is `w`.
- **At the edge.** At `x0` = a step's end, `find` gives the next step, whose limit is its own `w`. For `x0` the last f64 before `e`: at
  fraction below 1 the headroom is more than `(1 - fraction) w`; at fraction 1 it is `w - a`, which is within rounding of
  `e - x0` and can be zero or negative by a rounding of `e`. The floor `|e - x0|` (positive, since `x0 < e`) keeps the limit positive
  and reaching the end of the table step: the next point is `e`, in the next table step. The floor is the only place where a step can
  end past `w`, by the rounding of the endpoint `e` of the table: at most 2 ulps of `e`; the check below allows 4.
- This departs from "returns the table step's headroom" only by that floor and by the use of `dir`; both are reported.

## 4. Reproduction on main (R0), before any change to `src/`

`tests/table.rs` gets (additions only, compiling on main): `ph` refactored into `ph_run(fraction, last, source)` (`ph(ctl)` calls it at 0.3,
last 4, as before: no existing test changes), a `Bare` wrapper that forwards `pattern` and `jets` and nothing else (a caller that does not
override `limit`), and a `Recorder` that logs each `x0` the plane asks for. The step from `x0_j` is `x0_(j+1) - x0_j` (the last ends at xb),
its table step `i = find(x0_j)`, its reach `|x1 - s_i| / w_i`. A step is **past w** where `|x1 - s_i| - w_i > 4 * 2^-52 * max(|x1|, |s_i|)`.

Printed per lane (f64, dd, qd) and fraction (0.3, 0.5, 0.7, 1.0), at `last` 2 and 4: table steps, plane steps, steps past w, max reach / w,
the plane error and log-volume error with their bars. **Record, not a pass/fail.** Agreement with §4 of the note means the same
conclusions: f64 has 0 past at 0.3; dd and qd have some at 0.3 and the bars pass there; dd fails the log-volume bar at 0.7 and 1.0 and
passes at 0.5. Any other result is a discrepancy, reported with both numbers.

**D0, the digest of the unchanged callers.** FNV-1a over every part of the plane's columns and `ln_vol` after PH at fraction 0.3, `last` 4,
through `Bare`, in f64, dd and qd, together with the plane step count: printed on main, then written into a new test as constants, and
asserted equal on the branch. Beyond it, **every existing test passes unchanged** and the digests the existing tests print (`tests/plane.rs`
prints one per case, `tests/table.rs` asserts its own) are equal in the logs of main and of the branch (`diff` of the digest lines).

## 5. Checks of the branch, each with a control

| id | check (planted truth) | pass rule, fixed now | control, and what it must do |
|---|---|---|---|
| L1 | a constant limit `L` on P1 (constant J, exact plane and log-volume), `L` = 0.07 and 0.2, path [0, 1.3]; the source's `jets` recorder gives every step | the recorded step list equals an independent simulation of the rule (cap `L`, end rule 0.6 / 0.5, `x1 = x0 + L`) bit for bit; every step is at most `L`; the last ends at xb; P1's plane and log-volume bars of tests/plane.rs pass | `PlaneControl::NoLimit` (feature `mutate`: the cap ignored): the list differs and a step exceeds `L`, the check fires |
| L2 | `L` above every planner step (1e9) and infinity | the plane's digest equals the digest of the same run through `Bare` | a binding `L` (0.07) gives a different digest, so the equality can fail |
| L3 | edge cases: path of 4 ulps with `L` = 1 ulp; `L` = 0, NaN, -1; `L` below half an ulp | 4 steps each of one ulp, ending at xb; the three bad limits panic with "limit"; the last panics with "does not move" | the same path without the cap takes 1 step (`NoLimit`), so the 4-step check fails |
| L4 | `TableJets::limit` on a table of PA (poles behind, pieces) at fractions 0.3 and 1.0, lanes f64 and dd: x0 = start, start + t len (t = 1/4, 1/2, 3/4), the last f64 before the end, the end, and `dir` against the table | equals the formula of §3 recomputed in the test from `bounds` and `width` (not `headroom`), is positive everywhere, equals `Table::headroom` along the table's direction at fraction 0.3, at the start equals `width`, at the end equals the next step's `width` | wrong inputs: a limit that ignores `dir`, one that is `headroom` without the floor (declared to fire at fraction 1.0 in some step of PA: where the rounded end `e` lies past `s + w`, the last f64 before `e` has `w - a` below `e - x0`; if no step does, that wrong input is silent and is reported as such), and one scaled by 1.001: each reported as violations |
| L5 | PH at fractions 0.3, 0.5, 0.7, 1.0 in f64, dd, qd through `TableJets` with its limit | no step past w (the §4 rule); C4's bars (plane 1e4 eps; ln_vol 1e4 eps max(1, exact)); the plane steps finish | `NoLimit` through `TableJets`: its step list is the `Bare` one bit for bit (the declared identity), steps past w > 0 in dd and qd at 0.3 and the log-volume bar fails in dd at 0.7 and 1.0 |
| L6 | f64 at 0.3: the cap never binds there (R0: 0 past) | `TableJets` digest equals the `Bare` digest | none needed: it is the control of L5's dd digest, which differs |

- Mutations to run once and watch exit non-zero: `NoLimit` on L1, L3, L5 (`--features mutate`), the three wrong inputs of L4.
- Not run here: aarch64 (NEON); the coordinator runs it. x86_64 here: default (SSE2), `--features portable`,
  `RUSTFLAGS="-C target-feature=+avx2,+fma"`; digests equal bitwise across the three (D0, the step list digests of L5 and `tests/plane.rs`).
- Gates: `cargo fmt` (width 120); `cargo clippy --all-targets --features mutate -- -D warnings` and with `--features portable,mutate`;
  `cargo test --release` for the tests that call the plane (`plane`, `plane_complex`, `table`) on the three builds; the whole suite once on the default build if it fits in 30 minutes.
- Limits of what this shows: the PH problem is one problem (a pole behind the path, an exact solution); the limit is a bound on the
  table's reach, not on the plane's error, which the planner's tol still sets. Statuses: all results are *numerical evidence*; the reach
  bound is by construction of `limit` (*checked*: L4 against the formula, L5 against the table's widths), not proved.

## Design as run

(Filled in below as the runs finish; each departure from the sections above is listed with its reason.)
