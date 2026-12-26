# #356: `Branch::Auto` for multishoot's `implicit` module: report

Machine sprite2 (x86_64, rustc 1.99.1), clone `~/lib356/multishoot` on `feat/branch-auto` (from af6bc68), nothing committed. All numbers are
**numerical evidence**. aarch64 (NEON) was not run: it is yours. rustfmt and clippy are 1.99.1 here; they have not run on 1.100.

## Answer

`Branch::Auto { reach }` is in, with `Branch::AUTO` (`reach` 4 planned steps). All three acceptance items are met. **It is not the rule the issue words**: "Conserve while |A0|
stays above a threshold, Project near a zero of A0" does not work, and I built and ran it first. Its run (run 1, kept) met 6 of 9 closed-form cells in dd and qd at every threshold from 1e-3 to 1e9.
Cause (a trace of K-B, `dev_trace_kb.log`): a `Conserve` step from x = 1.5 stops short of the crossing at sqrt 3 (h 0.2224, distance 0.2321) and the following steps shrink to `Tiny`,
while `Project` takes one step of 0.2585 across it. At x = 1.5, `|A0|` is still 3.3 % of its largest value; any threshold on `|A0|` that is low enough to leave other walks alone acts a
step too late. What works: after forming the `Conserve` series, take A0's series in the planned step, `a0 + a1 s + a2 s^2`; if it has a real root ahead within `reach` planned steps, correct y''
once (as `Project`) and form the series again.

Things you may not expect:

- **Cost.** Away from a zero a step costs a `Conserve` step. A step that triggers costs a second Taylor recursion on top of the correction, so near a double root `Auto` makes more
  recursions than `Project`: K-B 27, 29, 30 (f64, dd, qd) against 17, 18, 19. It saves `Project`'s correction at the steps that do not trigger, and nothing else. On Q-B, which `Conserve`
  crosses unaided, `Auto` triggers at 9 of 15 to 17 starts (24 to 26 recursions against 16), because a concave quadratic past a maximum of A0 has a root that A0 does not.
- **Where `Auto` does not help.** A branch whose N-terms fall faster than the conserved residual: D = (y'' + 3y' + 2y)(y'' + 3y' + 3y) on exp(-x) to x = 40 is 2.4e9 from the closed form in f64 under
  `Conserve` and `Auto` (bit for bit; no zero ahead, no correction) and 1.3e-14 under `Project`. Folds: F1 `Auto` equals `Conserve` (the recorded f64 drift stays); F2 equals `Project` in f64.
- **API.** `Branch` loses `Eq`; the new variant and the new field `WalkOut::corrections` break exhaustive matches and struct literals. `ImplicitControl` gains `AutoNoReform` and `AutoRawQuad`
  (src/control.rs, which you said I may touch for this), and one match arm of the existing `declared` in tests/implicit.rs lists them: the only edit of an existing test.

## Acceptance

| criterion | result |
|---|---|
| With `Auto`, K-B, R-B, R-D's 9 cells and their crossings are met in every lane | **MET**: 27 of 27 closed-form and 21 of 21 crossing cells in f64, dd, qd, which holds the 9 and the 6. Worst error against bar: 3.8e-14 (1.1e-10), 4.7e-30 (1.2e-26), 8.8e-62 (1.5e-58) |
| On the branches without a double root, steps within 5 % of `Conserve`'s | **MET, trivially**: Q-A, E-up (`(y''-y)(y''-2y)` on exp x) and D to x = 5, each with hmax 0.3 and uncapped: 17 gated cases, steps +0.00 %, 0 corrections. One case dropped (dd, D uncapped: `Conserve` misses its closed form, 4.9e-26 against 1.2e-26) |
| A threshold set too low fails K-B | **MET**: `Auto { reach: 1e-3 }` fails the declared 5 cells per lane (K-B, R-B, R-D closed form; K-B, R-B crossings), 48 cells, 0 deviations |
| (extra) `Project` and `Conserve` keep their bits | **MET**: the 36 tests of af6bc68, including the pinned digests printed on aarch64, pass unedited on x86_64 default, `portable` and `+avx2,+fma` |
| (extra) `Auto` equal across backends | **MET** on x86_64: digests f64 `82760bdc8ad8fd79 9b52397bd0948894`, dd `eac3efdd0c5149a6 3f3887e34d74c29f`, qd `28c74f1ffae6bc95 760d92a146403304`, pinned in the tests; aarch64 to be compared |
| (extra) the open question: does `Auto` change Q-B, K-A, K-C, R-A, R-C? | Yes: 9, 1, 2, 1, 2 corrections; they stay met. `Conserve` meets them because the step that holds the crossing is 1.05 to 1.32 times the distance to it (K-B's second crossing is approached from 1.5 with a shorter step). One deviation from the declared prediction below |

Controls, each with its fire set declared before it ran (NOTE.md, DESIGN.md, DESIGN_A1/2/3.md): `reach` 1e-3 and `AutoNoReform` fail the 5 cells per lane and no other (96 cells, 0 deviations);
`reach` 0 has `Conserve`'s digests and not `Project`'s; `h_scale` 0.5 fails rule B on 17 of 17; the three closed-form controls fail on `Auto` K-A; `AutoRawQuad` differs from the scaled walk at
2^520 and 2^-540 and not at 2^+-100 (12 of 12 as declared); `Auto` is bit-identical when N is scaled by 2^-540, 2^-100, 2^100, 2^520 (12 of 12).

## Commands and exit codes (logs in `raw/I356-negative-mass-sprite2/`, from `~/lib356/multishoot`, `nice -n 10`, `-j 4`, `OMP_NUM_THREADS=1`)

| command | exit |
|---|---|
| `cargo test --release --features mutate --test implicit`, af6bc68 before any edit (36 passed, premise: 9 + 6 cells NOT MET under `Conserve`, recorded) | 0 |
| run 1: `-- auto_` with the threshold-on-`|A0|` rule | 101 (rule A not met; kept) |
| run 2, run 3: `-- auto_` with `Auto { reach }` (digest pins still 0, rule B on the unsound decay case) | 101, 101 |
| `-- auto_digests` on default, `--features portable,mutate`, `RUSTFLAGS="-C target-feature=+avx2,+fma"`: equal digests | 101 x 3 (placeholder pins) |
| `cargo test --release --features mutate` (whole suite, 579 passed, 1178 s) | 0 |
| `cargo test --release --features portable,mutate` (whole suite, 579 passed, 1289 s) | 0 |
| `RUSTFLAGS="-C target-feature=+avx2,+fma" cargo test --release --features mutate` (whole suite, 579 passed, 591 s) | 0 |
| `--test implicit` with `auto_open_steps_*` added: default, portable, avx2 (73 passed each); without `mutate` (61 passed); after the last comment edits (73) | 0 x 5 |
| `cargo fmt -- --check` (width 120) | 0 |
| `cargo clippy --all-targets --features mutate -- -D warnings`; the same with `portable,mutate` | 0, 0 |
| `cargo check --release`; `cargo doc --no-deps --features mutate` (no warnings) | 0, 0 |

The whole-suite runs predate the last test added (`auto_open_steps_*`, report only) and comment edits in tests/implicit.rs; `src/` and `README.md` did not change after them. `--test implicit` was rerun on all three builds after.

## What failed or disagrees

1. **The rule of the issue (threshold on `|A0|`)** failed rule A (above). Amendment A1.
2. **My planted case E-down was not planted truth**: `Conserve` and `Project` both missed its closed form by 1e18 to 1e23 (y'' = y has a partner mode exp(x), excited by rounding, amplified by exp(2x)). Replaced by D, stable. A1.
3. **`Auto` inherits `Conserve`'s limit on decay** (above). D to x = 5 is gated; D to x = 40 is reported (`auto_decay_long_*`). In dd with no step cap `Project` itself is 1.8e-26 against a bar of 1.2e-26;
   A2 had declared it within bar, so that prediction failed and the check is report only.
4. **The prediction of A3 failed twice**: for f64 R-B the walk reached the avoided region (D 7e-8) and then passed sqrt 3 with h / D 1.106 (declared: stalls with h / D < 1); f64 K-B stalls with h / D 0.000 at D 8.5e-8, not 0.5 to 0.7 as dd and qd.
5. **The 5 % rule is met because `Auto` is `Conserve` there**, not because the rule is tuned; it does not test the rule where it acts. On the double-root branch Q-B, dd and qd take one step more (+6.3 %) and 9 corrections.
6. **Unexplained**: under the first rule only, rule S differed by a bit in qd and octo-double K-B ended `NonFinite` after 11 steps. Neither occurs under the final rule (rule S met in qd, `auto_octo_double` met);
   I did not trace them and the first rule is dropped.
7. `reach` 4 was fixed before the grid and is not tuned from it. The grid (identical in f64, dd, qd) meets rule A for every reach from 2 to INFINITY and fails one closed-form cell at 1 and three at 0.5 and below;
   the planted set does not bound `reach` from above, and the cost of spurious corrections against `reach` was not measured. No wall-clock timing was taken: costs here are counts of recursions.

## Recommended follow-ups

- Decide the trigger from the previous step's series at its end (A0 and its slope there), so a triggering step needs no second recursion; or skip the second recursion when the correction is bitwise zero (K-A f64, qd).
- Replace the quadratic by a test that A0's series changes sign or falls within the step (the series is valid only inside the planned step), which would stop the triggers past a maximum (Q-B).
- A trigger on the drift of N (`n_rel_pre_max` against a tolerance) for the decay case, where `Auto` equals `Conserve` and fails; `drift_tol` already stops the walk, it does not correct.
- Run the suite on aarch64 and compare the three `AUTO` digests; rerun fmt and clippy on 1.100.
- Decide whether `Branch` losing `Eq` and `WalkOut` gaining a field make this a major release (12.0.0 now).
- Test the stall at the second crossing against the checkpoints: K-B with landings other than 0.5 and 1.5 should show whether `Conserve` meeting x = 1 and stalling at sqrt 3 is the step landing.

## Files

`~/out356/`: `NOTE.md` (design first, then A1, A2, A3 and the results), `DESIGN.md` (sha256 e5284034...6ce9d, saved before any run; DESIGN_A1/A2/A3.md amendments, each before the run it affects),
`multishoot_branch_auto.diff` (`git add -N . && git diff`; README.md, src/control.rs, src/implicit.rs, tests/implicit.rs: +740 -19), `PR.md`, `COMMITS.md`, `raw/I356-negative-mass-sprite2/` (README and the logs).
Files outside the clone and the output folder were not written. Not touched: src/table.rs, src/control.rs apart from two variants, tests/table.rs, README's table section.
