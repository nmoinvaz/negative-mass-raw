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

Everything above is as saved in `DESIGN.md` at 03:47 UTC, before the first run of record. What the runs changed, and why:

1. **`tests/table.rs`**: `ph` became `ph_run(ctl, fraction, last, via)`; `ph(ctl)` calls it with the old arguments (0.3, default `last`,
   through `TableJets`), so every existing test is as before. The scratch tests that printed R0 and D0 on main (`reach_table_*`,
   `bare_digest_all`) were replaced by the checks below once the numbers were recorded.
2. **An existing test changed on purpose.** `ph_controls_dd` and `ph_controls_qd` asserted that the table control `FractionOne` fails PH's
   log-volume bar. With `TableJets::limit` it does not: the plane stays inside the width, so the control is silent through the capped plane
   (dd ln_vol error 2.4e-30 against a bar of 3.8e-27; qd 1.1e-62 against 4.7e-59). The behavior change is the one the issue asks for.
   `FractionOne` is now run through the plane with `NoLimit` (its error is the old one, 2.2e-23 in dd and 5.2e-47 in qd), and a new test
   (`ph_fraction_one_is_capped_all`) asserts it is silent with the cap. `LooseTail` is a wrong width, which the cap does not repair: it still
   fails the bar in dd and qd (1.2e-22 and 1.5e-37) through the capped plane, as before. The coordinator should confirm this reading.
3. **Floor in `TableJets::limit`: tested.** With plain `headroom` (the issue's wording) PH at fraction 1.0 stops in every lane with
   "Plane::advance: step 6.5e-19 does not move x = 0.004" (f64; dd 1.1e-19 at 0.0019, qd 2.7e-19 at 0.0024; `exp_headroom_only.log`):
   the plane takes the last f64 before a table step's end, where the room left in the width is rounding. Fractions 0.3, 0.5 and 0.7 pass
   either way. With the floor (the distance to the table step's end) every fraction runs. The floor is the departure from the issue.
4. **L6 folded into D0.** `ph_uncapped_digest_*` assert the `Bare` digest (the constants of main) and that `TableJets` has the same digest in f64
   and a different one in dd and qd.
5. **L2's reference** is the digest `p1` prints (a source with no override), which the existing tests print on main as well: equal.
6. **No step-count rule.** A bound on the plane's step count under the cap was written into the first draft of the L5 check and removed: the design
   has no such rule, and the counts are reported instead (below).
7. **Two mutations of `src/plane.rs` not in the design**, run once each and restored: the endpoint nudge removed, and the cap applied after the
   end rule. Each fails L1 (`mut_no_nudge.log`: 4 tests fail; `mut_cap_late.log`: 3 tests fail).
8. **Clippy** flagged a negated float comparison and a complex closure type in my L4 helper (`type_complexity`); fixed with `is_nan() || <= 0` and a
   type alias. Both clippy runs are clean.

## Results

All runs on sprite1 (x86_64, no aarch64), logs in `raw/I256-negative-mass-sprite1/` with exit codes; tables below are produced from them by
`raw/I256-negative-mass-sprite1/tables.py` (the rows are the `REACH` lines of the logs; "Main" is `main_reach.log`, "Jets" `br_base_mutate.log`).

### R0: the reach on main, beside #192's §4

#192's §4 (decimal arithmetic, `last` 2, dd and qd) against the lanes, at fraction 0.3 and `last` 2: f64 0 of 86 past w, max 0.92 (here 0 of 86, 0.9181);
dd 6 of 90, 1.03 (here 7 of 90, 1.0336); qd 22 of 95, 1.13 (here 23 of 95, 1.1361). Table and plane step counts equal the note's (116/86, 150/90, 186/95).
At `last` 4, the library's default, the reach is larger: dd 12 of 90 (1.0722), qd 30 of 95 (1.1676).

dd's sweep in the note: 0.5 passes with 25 past (1.25); 0.7 fails (1.0e-26 against 1.2e-27, 57 past, 1.44); 1.0 fails (1.0e-23, 1.61). Here at `last` 2: 0.5 passes with 25 past
(1.2633); 0.7 fails (1.981e-25 against 3.819e-27, 57 past, 1.4631); 1.0 fails (2.123e-22, 48 past, 1.6863). **Same conclusions, different numbers**: the counts agree to one at 0.3
and exactly at 0.5 and 0.7; the reach is 1% to 5% longer; the log-volume errors at 0.7 and 1.0 are 20 times those of the decimal prototype (the lanes add roundoff
and the cap-free plane's truncation is as in the note; not investigated further); the bar here is `1e4 eps max(1, |exact|)` with |exact| = 31, so 3.8e-27 where the note's 1.2e-27 is
`1e4 eps`. **A result the note did not list**: qd fails the log-volume bar at fraction 0.5 too (4.3e-56 at `last` 2, 4.1e-58 at `last` 4, against 4.7e-59), and at 0.7 and 1.0.


R0: main, no override of `limit` (`main_reach.log`)

| lane | last | fraction | table steps | plane steps | past w | max reach / w | ln_vol error (bar) | bars |
|---|---|---|---|---|---|---|---|---|
| f64 | 2 | 0.3 | 116 | 86 | 0 | 0.9181 | 7.105e-15 (3.440e-11) | pass |
| f64 | 2 | 0.5 | 72 | 86 | 12 | 1.1602 | 3.908e-14 (3.440e-11) | pass |
| f64 | 2 | 0.7 | 53 | 86 | 25 | 1.3831 | 8.882e-14 (3.440e-11) | pass |
| f64 | 2 | 1.0 | 39 | 86 | 38 | 1.5629 | 1.758e-11 (3.440e-11) | pass |
| f64 | 4 | 0.3 | 125 | 86 | 0 | 0.9699 | 3.553e-15 (3.440e-11) | pass |
| f64 | 4 | 0.5 | 77 | 86 | 18 | 1.2071 | 3.197e-14 (3.440e-11) | pass |
| f64 | 4 | 0.7 | 57 | 86 | 26 | 1.3938 | 2.132e-14 (3.440e-11) | pass |
| f64 | 4 | 1.0 | 41 | 86 | 40 | 1.7138 | 1.205e-11 (3.440e-11) | pass |
| dd | 2 | 0.3 | 150 | 90 | 7 | 1.0336 | 9.861e-31 (3.819e-27) | pass |
| dd | 2 | 0.5 | 92 | 90 | 25 | 1.2633 | 1.006e-29 (3.819e-27) | pass |
| dd | 2 | 0.7 | 68 | 90 | 57 | 1.4631 | 1.981e-25 (3.819e-27) | FAIL |
| dd | 2 | 1.0 | 49 | 93 | 48 | 1.6863 | 2.123e-22 (3.819e-27) | FAIL |
| dd | 4 | 0.3 | 158 | 90 | 12 | 1.0722 | 1.381e-30 (3.819e-27) | pass |
| dd | 4 | 0.5 | 97 | 90 | 30 | 1.3067 | 5.325e-30 (3.819e-27) | pass |
| dd | 4 | 0.7 | 71 | 90 | 33 | 1.5239 | 1.152e-26 (3.819e-27) | FAIL |
| dd | 4 | 1.0 | 51 | 92 | 50 | 1.7274 | 2.236e-23 (3.819e-27) | FAIL |
| qd | 2 | 0.3 | 186 | 95 | 23 | 1.1361 | 2.089e-62 (4.662e-59) | pass |
| qd | 2 | 0.5 | 114 | 95 | 37 | 1.3269 | 4.289e-56 (4.662e-59) | FAIL |
| qd | 2 | 0.7 | 83 | 97 | 51 | 1.5042 | 8.786e-51 (4.662e-59) | FAIL |
| qd | 2 | 1.0 | 60 | 98 | 59 | 1.7587 | 1.079e-44 (4.662e-59) | FAIL |
| qd | 4 | 0.3 | 193 | 95 | 30 | 1.1676 | 2.362e-62 (4.662e-59) | pass |
| qd | 4 | 0.5 | 118 | 95 | 37 | 1.3069 | 4.061e-58 (4.662e-59) | FAIL |
| qd | 4 | 0.7 | 86 | 96 | 47 | 1.5115 | 4.449e-52 (4.662e-59) | FAIL |
| qd | 4 | 1.0 | 62 | 97 | 61 | 1.7109 | 5.170e-47 (4.662e-59) | FAIL |

Branch, `TableJets` with its limit (`br_base_mutate.log`)

| lane | last | fraction | table steps | plane steps | past w | max reach / w | ln_vol error (bar) | bars |
|---|---|---|---|---|---|---|---|---|
| f64 | 2 | 0.3 | 116 | 86 | 0 | 0.9181 | 7.105e-15 (3.440e-11) | pass |
| f64 | 2 | 0.5 | 72 | 92 | 0 | 1.0000 | 1.066e-14 (3.440e-11) | pass |
| f64 | 2 | 0.7 | 53 | 92 | 0 | 1.0000 | 1.421e-14 (3.440e-11) | pass |
| f64 | 2 | 1.0 | 39 | 101 | 0 | 1.0000 | 1.066e-14 (3.440e-11) | pass |
| f64 | 4 | 0.3 | 125 | 86 | 0 | 0.9699 | 3.553e-15 (3.440e-11) | pass |
| f64 | 4 | 0.5 | 77 | 96 | 0 | 1.0000 | 7.105e-15 (3.440e-11) | pass |
| f64 | 4 | 0.7 | 57 | 92 | 0 | 1.0000 | 7.105e-15 (3.440e-11) | pass |
| f64 | 4 | 1.0 | 41 | 104 | 0 | 1.0000 | 2.487e-14 (3.440e-11) | pass |
| dd | 2 | 0.3 | 150 | 90 | 0 | 1.0000 | 9.861e-31 (3.819e-27) | pass |
| dd | 2 | 0.5 | 92 | 109 | 0 | 1.0000 | 5.916e-31 (3.819e-27) | pass |
| dd | 2 | 0.7 | 68 | 93 | 0 | 1.0000 | 1.381e-30 (3.819e-27) | pass |
| dd | 2 | 1.0 | 49 | 117 | 0 | 1.0000 | 1.972e-31 (3.819e-27) | pass |
| dd | 4 | 0.3 | 158 | 91 | 0 | 1.0000 | 5.916e-31 (3.819e-27) | pass |
| dd | 4 | 0.5 | 97 | 114 | 0 | 1.0000 | 7.889e-31 (3.819e-27) | pass |
| dd | 4 | 0.7 | 71 | 92 | 0 | 1.0000 | 7.889e-31 (3.819e-27) | pass |
| dd | 4 | 1.0 | 51 | 124 | 0 | 1.0000 | 2.367e-30 (3.819e-27) | pass |
| qd | 2 | 0.3 | 186 | 95 | 0 | 1.0000 | 8.128e-63 (4.662e-59) | pass |
| qd | 2 | 0.5 | 114 | 128 | 0 | 1.0000 | 6.837e-64 (4.662e-59) | pass |
| qd | 2 | 0.7 | 83 | 102 | 0 | 1.0000 | 3.798e-64 (4.662e-59) | pass |
| qd | 2 | 1.0 | 60 | 138 | 0 | 1.0000 | 9.572e-63 (4.662e-59) | pass |
| qd | 4 | 0.3 | 193 | 98 | 0 | 1.0000 | 1.231e-62 (4.662e-59) | pass |
| qd | 4 | 0.5 | 118 | 132 | 0 | 1.0000 | 1.595e-63 (4.662e-59) | pass |
| qd | 4 | 0.7 | 86 | 105 | 0 | 1.0000 | 9.875e-64 (4.662e-59) | pass |
| qd | 4 | 1.0 | 62 | 143 | 0 | 1.0000 | 1.071e-62 (4.662e-59) | pass |

NoLimit rows: 24; digests different from the Bare row of the same cell: 0
R0 (main) rows: 24; digests different from the branch's Bare row: 0


### Checks of the branch

| id | result |
|---|---|
| L1 | pass in f64, dd and qd: the step list equals the simulation bit for bit in all 7 cases (constant cap, a cap that changes at 0.5, the end rule, backward, 4 ulps forward and backward, a rounded endpoint); no step above its cap; P1's bars hold. Control `NoLimit`: fires in all 7 cases and 3 lanes. Wrong inputs (a cap 10% off in the simulation, a simulation without the nudge) fire. |
| L2 | pass: caps of 1e9, `f64::MAX` and infinity give P1's digest, step count and hmax (`7e906df2642821ce`, `ab709dbd60d70261`, `fd7ff18f5af9c804`), equal to main's; a cap of 0.04 changes it. |
| L3 | pass: 4 steps of one ulp, forward and backward, in every lane; a limit of 0, -1 and NaN panics with "limit .. at x = 1 is not positive"; a quarter ulp panics with "does not move x = 1". Under `NoLimit` the ulp path takes 1 step: the check fires. |
| L4 | pass in f64 and dd at fractions 0.3 and 1.0: `TableJets::limit` equals the formula at every sample (start, quarter, half, three quarters, last f64 before the end, the end; both directions): 5 or 6 samples per table step, 2 directions (274 and 371 table steps at 0.3, 88 and 115 at 1.0, in f64 and dd). The floor decides at 0 samples at 0.3 and at 185 (f64, 88 steps) and 215 (dd, 115 steps) samples at 1.0. Wrong inputs fire: ignoring `dir` (1096 / 1484 violations), no floor at fraction 1.0 (222 / 257), a 1.001 scale (7119 / 9641). |
| L5 | pass: PH at 0.3, 0.5, 0.7, 1.0, `last` 2 and 4, f64, dd, qd: 0 steps past w, max reach / w 1.0000 (at most 1 + 1e-12 asserted), the bars of C4 pass in all 24 cells. `NoLimit` through `TableJets` equals the uncapped plane in all 24 cells (step list and digest, 0 differences, and equal to main's R0 rows: 0 digests differ), reproduces the reach table, and fails the bar at 0.7 in dd (1.152e-26 at `last` 4, 1.981e-25 at 2). Declared cells came out as declared. |
| D0 | pass: the uncapped plane's digest and step count at 0.3, `last` 4: f64 `ced1c61be47262de` (86), dd `e00b4ed3f3c78276` (90), qd `96c9a0ca84fa7d58` (95), as recorded on main before `src/` changed, equal on the branch on the default, portable and AVX2+FMA builds. f64's capped digest equals it; dd's (91 steps) and qd's (98 steps) differ. |
| existing tests | the digest lines of `plane`, `plane_complex` and `table` are the same on main and on the branch in the default and `mutate` builds (`diff` of the sorted lines: only the names of the replaced scratch tests differ); all suites pass. |
| backends | `plane`, `plane_complex` and `table` pass on default, `portable` and `+avx2,+fma`, all with `mutate`; every printed digest and reach line is the same on the three (176 lines each, `diff` empty). aarch64 not run. |

**What the cap costs.** More plane steps where the planner's step exceeded the room (last 4, f64 / dd / qd, plane steps without and with the cap):

| fraction | f64 | dd | qd |
|---|---|---|---|
| 0.3 | 86 / 86 (0%) | 90 / 91 (+1.1%) | 95 / 98 (+3.2%) |
| 0.5 | 86 / 96 (+11.6%) | 90 / 114 (+26.7%) | 95 / 132 (+38.9%) |
| 0.7 | 86 / 92 (+7.0%) | 90 / 92 (+2.2%) | 96 / 105 (+9.4%) |
| 1.0 | 86 / 104 (+20.9%) | 92 / 124 (+34.8%) | 97 / 143 (+47.4%) |

The planner's tolerance does not know the cap; a smaller `fraction` gives fewer capped steps at the cost of more table steps.

### Limits of what this shows

- One problem (PH: a pole behind the path, an exact solution) and one plane stepper setting (tol 100 eps, kt optimal, kj = kt). The cap bounds the plane's reach inside the table's width; it does not bound the
  error, which the table's `tail` and the planner's tolerance set. Status of the reach bound: *checked* (L4 against the formula from the table's own widths, L5 by the recorded step lists), not proved.
- A plane running against the table's direction is tested through the formula (L4: width + |x0 - start|), not through `advance`.
- The floor lets a step end past the width by the rounding of the table step's end (at most 2 ulps of it); L5 allows 4.

### Gates

| gate | result |
|---|---|
| `cargo fmt --check` (width 120) | exit 0 |
| `cargo clippy --all-targets --features mutate -- -D warnings`; with `portable,mutate`; and without features | exit 0, exit 0, exit 0 |
| `cargo test --release` (all 45 test files plus doc tests), default build, 3 test threads | exit 0 in 638 s: 47 `test result: ok` lines, none failed (run before the last edit, which only added two `allow(dead_code)` attributes to `tests/table.rs`; `plane`, `plane_complex` and `table` were rerun after it, default and `mutate`, exit 0, same digests) |
| `plane`, `plane_complex`, `table` with `mutate` on default, `--features portable` and `RUSTFLAGS="-C target-feature=+avx2,+fma"` | exit 0 on each; 176 digest and reach lines equal on the three |
| aarch64 (NEON) | **not run**: no aarch64 machine here; the coordinator runs it. The D0 constants and the digests in `tests/table.rs` are x86_64 values (the latter already carry the aarch64 ones, which this branch does not change) |
| the whole suite on `portable`, on AVX2 and with `mutate` | **not run** (the three plane-calling files were); the changes reach no other file |
