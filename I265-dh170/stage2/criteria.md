# I265-dh170 stage 2: criteria and fire sets, written before any run of the new code

Machine dh170-fedora. Issue https://github.com/nmoinvaz/negative-mass/issues/265. The clone is at multishoot af6bc68 with no
tracked file changed when this was written. `design.md` (design as approved) stays as it was; this file adds to it and
corrects it where a check below found an error.

## Corrections to design.md found while fixing the criteria

1. **T6's start is inside the stall region.** `design.md` T6 starts PG qd at 5 - 1e-14 and expects "the same Stall x".
   The exact-decimal prototype (`prototype_starts.py`, `prototype_starts.log`) stalls at the start itself after 0 steps
   there, in dd and qd (x = 4.99999999999999023003738329862244427204132080078125, 11 ulps below the pole): a step of
   0.3 w is under half an ulp. T6 now starts at 5 - 3e-14, which reaches the T1 Stall x after 19 steps in dd and qd.
   The 5 - 1e-14 start is T6b, with the Stall at its own start.
2. **The ladder's accepted rung is near overflow only where the path runs far past the first start.** The first guess is
   `ilog2(limit)`. With the pole ahead on a path that ends near it, `limit` is small and the guess is already right. T2b
   therefore puts the pole behind the start (path 5 + d to 10), where `limit` is about 5 and the ladder must descend.
3. **dd's ladder cannot be tested near overflow.** Its rungs are 148 decades apart (W = 17, nb 30), so the accepted rung
   sits 19 decades or more below overflow at every start where a first step can move (`margin_scan.py`). qd's rungs are 142
   decades apart (W = 8, nb 60), and a start exists 0.003 decades below overflow.

## Fire sets, per control and lane, declared before the runs

A control "fires" when its test's assertion fails. "Silent" means it must not fire.

| control | test | fires in | silent in |
|---|---|---|---|
| `NoExponent` (the rule reads the scaled coefficients as unscaled, `q` stored 0) | T1 | dd, qd | f64 (never retries) |
| `NoExponent` | T5 | dd, qd | |
| `ShiftNoExponent` (the lookup shifts by `delta`, not `delta 2^-q`) | T2a, T2b | dd, qd | |
| `CapUnscaled` (the cap not divided by `2^q`) | T3, always-scaled wrapper on the `DIGESTS` cases | f64: PA PC PD PF; dd: PA PC PD PE PF; qd: PA PC PE PF PS (14 cells) | f64: PB PP; dd: PB PP; qd: PB PD PP (7 cells) |
| `NoLadder` (W = 0: the first scaled attempt only) | T6, T6b | dd, qd | |
| input break: a source finite only at a rung `q <= -500` | T7 | f64, dd, qd | |

`CapUnscaled`'s cells come from the plain tables alone (`cap_unscaled_predicate.rs` and `cap_unscaled_predicate_from_plain_tables.log`,
run on af6bc68 before any new code). The scaled cap differs from the unscaled one by an exact power of two, so the
halving grid of the width search is the same and only a cap-bound step changes. With `q` the exponent of the previous
step's width (of `limit` on the first step), step i changes iff `q < 0` and `width(i) > limit 2^q / fraction`. A cell fires
iff some step does. A fire is a different step point or width, in at least one bit.

## Tests, with pass criteria

Notation: PG is `1/(x-5)` on [0, 10] unless a start is stated; `Stall x` is the prototype's
4.99999999999998667732370449812151491641998291015625 (dd, qd) and 4.99999999999999111821580299874767661094665527343750 (f64).
The sources opt in through `series_scaled`, forming `(out[k] * l) / d` with `l = 2^q` (bit for bit the plain value
times `2^(qk)`).

* **T1, C5 as worded.** f64, dd, qd. Passes iff `Err(Stall { x })` with `0 < 5 - x < 1e-9`, x equal to the Stall x
  above bit for bit, and the number of `series` calls 708 (f64), 999 (dd), 1051 (qd): the prototype's steps 707, 998,
  1050 plus the call that stalls. Control `NoExponent`: fires in dd and qd.
* **T2a, lookup on a scaled step.** PG from 0 to xb = 5 - 2e-14, dd and qd. `shifted_scaled` at x0 = 5 - 1e-12 and 5 - 3e-14,
  kj = nb, against `-(2^q / |d|)^k / |d|`, d = x0 - 5, in the next wider lane (qd for dd, od for qd). Passes iff every
  coefficient is finite, every order's relative error is at most 1e-27 (dd) and 1e-56 (qd), `q` equals `Table::scale(i)`
  of the step `find(x0)` names and is not 0, and `shifted` on the same step panics. Control `ShiftNoExponent`: fires.
* **T2b, at the rung the ladder accepts, closest to overflow.** The pole behind the start: PG from xa to 10, the plain
  series overflowing at xa. qd from xa = `f64::from_bits(0x401400000008fb0a)` (5 + 5.2269e-10; closed form: ladder
  rungs 2, -6, -14, accepted -14, order 59 about 0.003 decades below f64::MAX), dd from xa = 5 + 24 ulp (accepted
  rung -15, about 29 decades below). Passes iff `Table::scale(0)` is the predicted rung (-14 qd, -15 dd), and for
  x0 = start + t len of step 0 (t = 0, 1/4, 1/2, 3/4 and the last f64 before its end) every coefficient is finite with
  the T2a bar. If a coefficient is not finite or the bar is missed: stop and report; no margin rung is added and no bar
  is loosened. If the rung differs from the prediction: report it as a discrepancy. Control `ShiftNoExponent`: fires.
* **T3, covariance.** (a) The pole at 15 2^e on [0, 10 2^e], plain source, dd, e = -12, -9, 9, 12: step points and widths
  equal those of e = 0 times 2^e bit for bit, stored coefficient k equal to the e = 0 one times `2^(-e(k+1))`. Check broken
  once: against the e + 1 table, which must fail. (b) The always-scaled wrapper (its `series` non-finite, its
  `series_scaled` the plain series times `2^(qk)`) on the 21 `DIGESTS` cells: every step point and width equal to the
  plain table's bit for bit, and stored parts equal to the plain parts times `2^(q k)` with `q = Table::scale(i)`. Control
  `CapUnscaled`: fires in the 14 cells of the table above and is silent in the 7.
* **T4, opt-in without retry.** A wrapper around each of the 21 `DIGESTS` cases whose `series_scaled` panics gives the
  digest of `DIGESTS`, bit for bit, and `Table::scale(i)` is 0 for every step. Broken input: the always-scaled wrapper
  changes the digest in every one of the 21 cells.
* **T5, the first step starts past the overflow distance.** PG, dd from 5 - 1e-12 and qd from 5 - 1e-9. Passes iff
  `Err(Stall { x })` with x the Stall x bit for bit, and 126 (dd), 349 (qd) `series` calls (the prototype's 125 and 348
  steps plus the call that stalls). Control `NoExponent`: fires in dd and qd.
* **T6, the ladder.** PG from 5 - 3e-14, dd and qd. Passes iff `Err(Stall { x })` with the Stall x, 20 `series` calls (19
  steps and the stall), and on step 1 exactly 2 (dd; rungs 2, -15) and 5 (qd; rungs 2, -6, -14, -22, -30)
  `series_scaled` calls. Control `NoLadder`: returns `NotFinite` in dd and qd.
* **T6b, a start inside the stall region.** PG from 5 - 1e-14 (the f64 4.99999999999999023003738329862244427204132080078125),
  dd and qd. Passes iff `Err(Stall { x })` with x equal to the start, and 1 `series` call. Control `NoLadder`: returns
  `NotFinite` in dd and qd.
* **T7, no finite rung.** A two-function source whose plain output has an infinity at (f 0, k 5) and whose scaled output
  has one at (f 1, k 3). Passes iff `Err(NotFinite { f: 1, k: 3, .. })` (the last attempt, not the plain one), one `series`
  call, and `series_scaled` calls equal to `1 + ceil((q0 + 1000) / W)` with q0 = 3 on [0, 10]: 42 (f64, W 25), 60 (dd, W 17),
  127 (qd, W 8). Broken input: the same source finite at every rung `q <= -500` must return `Ok`, so that the assertion
  fails; it does in f64, dd and qd.
* **Panics, pinned with `should_panic`.** `shifted` on a scaled step whose unscaled coefficients overflow; a `TableJets`
  jet over a scaled step. Each message names `shifted_scaled`. The same two calls on a plain step return normally.

## What must stay equal

* Every one of the 21 `DIGESTS`, the C3 step lists (`tests/table_steps.in`) and #256's `ph_uncapped_digest_f64/dd/qd`
  (`0xced1c61be47262de, 86` f64; dd `0xe00b4ed3f3c78276, 90 / 0x0d1beb3e29f708bc, 91`; qd `0x96c9a0ca84fa7d58, 95 /
  0xcebdf13dd442dce5, 98`), with no existing test edited.
* The new tests' printed Stall x bits, source-call counts and digests identical, bit for bit, on the default build,
  `--features portable` and `RUSTFLAGS="-C target-feature=+avx2,+fma"`.
* `cargo fmt`, `cargo clippy --all-targets --features mutate -- -D warnings`, and once with `--features portable,mutate`
  clean. aarch64 is not available on dh170.
