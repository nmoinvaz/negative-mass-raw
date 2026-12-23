# Report: multishoot, several crossings in one step and the zero estimate at the ends of the range (negative-mass#229)

Branch `fix/implicit-in-step-crossings` in `~/w229`, three commits on main 46fe659, committed locally and not pushed. Raw logs:
`~/out229/raw/I229-negative-mass-sprite2/` (README first). Design: `~/out229/DESIGN.md`.

## Answer

All three acceptance criteria are met, with two things to know (see "What failed or disagrees").

- The N = z(z - (x^2 - 1)) walk from -2 to 2 now reports both crossings, at -1 and 1, in f64, dd and qd, each located within the lane's bar. The control `NoStepCrossings` removes the in-step detection and the test fails in all three lanes (0 crossings of 2).
- The estimate of a Pivot stop is now formed with the powers of two kept apart. The 2^-1000 restart (scale 2^100) gives x = -2^-1000. A sweep over 276 combinations of exponents (-1000 to 1000) of a0, a1, a2 and the scale gives an estimate right to the bar or none; the same sweep on the old displacement has 11 wrong estimates (x = 0 where the displacement is as large as 2^-400 or 2^-900).
- The sign of a crossing bracket's end is read from the series scaled by a power of two. A series near MAX no longer gives a wrong located zero.
- The f64, dd, qd and od digests are unchanged by all three commits.

## What main already did for item 2 (premise check)

Main still documented "a step across two zeros is not seen", so item 1 was open in full.

| piece | on main | still missing, and done here |
|---|---|---|
| `beta a0` overflow or underflow before the division (a3e403e, 7c7a0b7) | done | none |
| `x + s l` overflow while the coordinate is finite (7c7a0b7) | done | none |
| `rho`'s squares out of range (a2b0205, a3e403e) | done, with the quotient `(a0/a1)(a2/a1)` | the quotient `a0/a1` itself overflowed or underflowed: formed now from significands and a power of two (`quotient_rho`) |
| the displacement `s l` | `s = -beta a0 / a1` in step units, then times `l` | `s` underflowed (2^-1100) or overflowed where `s l` is an `f64` (the open thread at `src:1260`): `zero_x` |
| `step_scale`, 2^1023 (bf2b1d8) | done, not this item | none |
| bracket end signs near MAX | `sign(+-inf)` was taken | the series is scaled first |

I could not read the CodeRabbit thread itself (no GitHub access). I took its content from the #219 raw README ("src:1260 scale after the displacement rounds", and the issue's "scale 2^100, pivot 2^-1000, 2^-1000 off in absolute terms") and reproduced it: a walk from -2^100 to 0 has the scale 2^100 at 0, and main returns x = 0.

## Acceptance

| criterion | result |
|---|---|
| N walk reports both crossings in f64, dd, qd; a control removes the detection and the test fails | met: `step_crossings` ([-1, 1], backward [1, -1], three zeros [-1, 0, 1], none, tangent). Control `NoStepCrossings` fails it in f64, dd, qd (`final_test_mutate.log`: `[FIRED] control NoStepCrossings against step_crossings`) |
| 2^-1000 restart and the round-5 cases give the estimate to the lane's precision or none, each with a test | met: `zero_restart`, `zero_far_apart`, `zero_sweep`, `bracket_sign`; the round-5 tests (`zero_numerator_underflow`, `coordinate_overflow`, `rho_fallback_overflow`, `zero_numerator_overflow`, `backward_crossing`, `tangent_near_root`, `tangent_midpoint`) still pass and their controls still fire. On main's source the five new tests fail in all three lanes (`main_new_tests.log`, exit 101) |
| f64, dd, qd, od digests of #219 unchanged or explained | f64 and od: equal to 5513db7 and unchanged. dd and qd: unchanged by this branch; they already differ from 5513db7 on main (see below) |
| every check can fail | met, see the controls table |
| results do not depend on the SIMD backend | met on x86_64 SSE2 (default), `--features portable` and `-C target-feature=+avx2,+fma`: the same eight digests, bitwise. aarch64 NEON not run (no such machine here) |

### Digests

| lane | 5513db7 (#219 raw README) | main 46fe659 (measured here) | this branch |
|---|---|---|---|
| f64 | b124d44e9758f1a1, 50775575530f4fa9 | same | same |
| dd | 92ec461781147d77, 13ac06786e54ccb1 | 75f098e8ac39031e, debfc379074bbd3b | same as main |
| qd | 75902b0bf76ced2a, b37fa8d9cb20094f | 30db698711068c6c, a0b2a98978b601c8 | same as main |
| od | 10f1b89a823ad3c3, 1d9549c94134d037 | same | same |

The dd and qd values moved between 5513db7 and main when `deps: take multidouble 9.0.0` changed the dd and qd divides; this branch does not move them. Why none moves here: the digest cells have at most one sign change per step, so stage 2 of the detection does not run and the single crossing goes through the old whole-step path; the displacement and the scaling of the series are exact powers of two where nothing leaves the range.

### Controls (each run once, watched failing; `feature = "mutate"`)

| control | restores | fails | seen in |
|---|---|---|---|
| `NoStepCrossings` | no reading of interior points | `step_crossings` | `final_test_mutate.log` (f64, dd, qd) |
| `LostScale` | the old displacement | `zero_restart`, `zero_far_apart`, `zero_sweep` | same |
| `DoubleFirst` (existing) | `a0/a1` in step units in the exponent | `zero_far_apart` (a row added), `rho_fallback_overflow` | `final2_edge_controls.log` |
| `RawSign` | the unscaled series | `bracket_sign` (f64: located at 0.111, off by 0.507; dd, qd: not located) | same |
| `ProductFirst`, `ProductX`, `PlainRho` and the others | unchanged | their old tests | same |

96 control cells fire (81 before; 15 added: 5 rows x 3 lanes). `declared` got three arms because its match is exhaustive. No existing test was edited.

### Cost of reading A0 inside a step (a step with none)

`WalkOpts::step_samples`, default 8, 0 turns it off. Walk of K-A from 0 to 0.9, best of many runs, two runs (`c3_cost.log`):

| lane | 0 samples | 8 samples | 16 | 32 |
|---|---|---|---|---|
| f64 (us per step) | 8.2 | 9.1 (+11.0%) | 9.7 (+18.3%) | 11.6 (+41.5%) |
| dd | 153.6 | 156.0 (+1.6%) | 158.3 (+3.1%) | 163.1 (+6.2%) |
| qd | 2093 to 2156 | 2095 to 2115 (within noise) | within noise | within noise |

## Commands and exit codes

All from `~/w229`, `nice -n 10`, `-j 4`. Logs: `final_*.log` (matrix before the last doc fixup) and `tip_*.log` (at the tip).

| command | exit |
|---|---|
| `cargo fmt --check` | 0 |
| `cargo clippy --all-targets --features mutate -- -D warnings` (matrix and tip) | 0, 0 |
| `cargo clippy --all-targets --features portable,mutate -- -D warnings` (matrix and tip) | 0, 0 |
| `cargo clippy --all-targets -- -D warnings` (matrix and tip) | 0, 0 |
| `RUSTDOCFLAGS="-D warnings" cargo doc --no-deps --features portable,mutate` (tip) | 0 |
| `cargo test --release --features mutate --test implicit` (matrix and tip): 36 passed | 0, 0 |
| `cargo test --release --features mutate --lib implicit` | 0 |
| `cargo test --release --features portable,mutate --test implicit`: 36 passed | 0 |
| `cargo test --release --test implicit` (no features): 28 passed | 0 |
| `RUSTFLAGS="-C target-feature=+avx2,+fma" cargo test --release --features mutate --test implicit`: 36 passed | 0 |
| new tests on main's source (`main_new_tests.log`) | 101, as intended |

The clippy and doc runs are the debug profile; the test runs are release.

## Commits (`git log --oneline main..`)

```
0965fbd implicit: report each sign change of A0 inside one step
1ccc62e implicit: scale A0's series before reading a crossing's bracket signs
804b925 implicit: carry the scale through the zero estimate's displacement
```

## What failed or disagrees

1. dd and qd digests at 5513db7 differ from main's (multidouble 9.0.0, not this work). The pinned constants in the tests are main's.
2. aarch64 NEON was not run: the machine is x86_64. The digests are pinned from aarch64 and match here on SSE2, portable and AVX2.
3. The design said `RawSign` removes "the scaling and the finite test". There is no finite test: after scaling, no partial sum at |s| <= 1 overflows and an overflow at |s| > 1 has the sign of the sum, so none is needed. A non-finite coefficient reads as no sign at `s = 0` for the whole-step path, as before. For the sub-bracket path, stage 1 skips non-finite samples, so stage 2 does not run on such a step. This path has no test.
4. The exponent's quotient fallback (`quotient_rho`) has no control of its own; the row `DoubleFirst` against `zero_far_apart` shows the defect it fixes (a0/a1 overflows), but it restores a worse order than main's, not main's exact code. On main the case is reachable only with a subnormal `a2`, so the underflow side (a0/a1 below 2^-1074) changes only `beta` by under 2^-50, which `Zero::beta` (an `f64`) cannot show. I did not test that side.
5. The tangent case in `step_crossings` (p = (x-1)^2, no crossing) was added after the first run of the others, and no control makes it fail: it guards against a false crossing and fails only if the detector flags a touch.
6. A walk detects a pair of zeros only if a sample point lies between them, so pairs closer than `1 / (step_samples + 1)` of a step can be missed. A stage 1 reading is `f64`: where A0's terms cancel to below `f64` roundoff at a sample, a flip is possible, and stage 2 then checks it with the lane's series (for f64 the lane is the same precision).
7. In the dd and qd lanes a value near 2^-1000 has parts below 2^-1074 that cannot be represented, so `zero_restart` and `zero_sweep` also accept an absolute error of 2^-1070.
8. Public API: `WalkOpts` has a new field `step_samples` (a struct literal outside `WalkOpts::new` no longer compiles) and a crossing's `x` where not located is the start of its bracket, not always the step's start (the same for a single crossing). `ImplicitControl` has three new variants under `mutate`. A subnormal `beta` now gives no estimate (before: an estimate). A release is the owner's call.

## Draft pull request

Title: `implicit: report each sign change of A0 inside one step and keep the zero estimate's scale`

Body:

A step of the implicit walk that passes two zeros of A0 and ends with the sign it started with reported none. A0 is now read at interior points of each step, and each sign change gets a crossing. The zero estimate and the crossing's bracket no longer lose the scale where a quotient or a Horner sum is out of the `f64` range.

- `WalkOpts::step_samples` (default 8, 0 for none) reads A0 in `f64` at that many interior points; a step with two or more sign changes forms the series of A0 once and locates one crossing in each bracket between neighbors of opposite sign. A step with one change is located as before, so the digests do not move. On a step with none it costs +11.0% in f64, +1.6% in double-double and nothing measurable in quad-double.
- The zero estimate's displacement is formed from significands and a power of two, so it is returned wherever the zero is a coordinate: the 2^-1000 pivot at scale 2^100 and a0 / a1 more than 2^1000 apart give the estimate, and a subnormal `beta` gives none.
- A0's series is scaled by the power of two of its largest coefficient before a crossing's bracket signs are read, so a partial sum that overflows and cancels later no longer gives a wrong zero reported as located.
- Controls `NoStepCrossings`, `LostScale` and `RawSign` restore each old behavior and make the new tests fail; the README and module docs no longer say a step across two zeros is not seen.

## Recommended follow-ups

1. Run the suite on aarch64 NEON (CI's NEON jobs) before merge; the pinned digests come from there.
2. Decide whether `step_samples` should default to 8 for the f64 lane, which pays +11.0%, or to 0 with the planner's callers setting it.
3. A test and a control for the underflow side of `quotient_rho` and for a non-finite series in the sub-bracket path (items 3 and 4 above).
4. Reply on multishoot#73's open `src:1260` thread with the commit and the test `zero_restart`, and resolve it, once the branch is a PR.
5. `Zero::beta` is an `f64`; a lane-precision `beta` would let the exponent's precision be checked at its own bar.
6. The release (version bump for the `WalkOpts` field) is the owner's call.
