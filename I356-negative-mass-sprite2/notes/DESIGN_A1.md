# Amendment A1 to the design of #356 (written after run 1, before any run of the rule it introduces)

Date: 2026-12-25 19:45 UTC. Run 1 (raw: `run1_auto_default.log`, `dev_trace_kb.log`) is kept; DESIGN.md is not edited.

## What run 1 showed (rule: Project where |A0| <= threshold sqrt(eps) a0_ref, default 1e3)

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

## Cause (dev_trace_kb.log, K-B, the crossing at x = sqrt 3)

`Project` from x = 1.5 takes one step of 0.2585 to 1.7585, over the crossing 0.232 away; |A0| / a0_ref is 0.033 at that start. `Conserve` takes
0.2224 from there (N held at eps puts a singular pair of the branch next to the crossing, so the series radius is about the distance), then every
step is 0.95 of the distance to the crossing, to `Tiny`. Any rule on |A0| against a size from the walk acts at |A0| / a0_ref <= 1.5e-5 (f64) and
far lower in dd and qd, when only steps of conserved N remain; by then (f64) the walk is within sqrt(eps) of the crossing, where a Newton correction
of a rounded N cannot say which of the two roots the state is on. The correction has to come before the step that would reach the zero.
This is the issue's own wording ("Project for a step that approaches a zero of A0"); the |A0| threshold of the issue's first sentence cannot see it.

## The rule (replaces sections 1, 2 and 3 of the design where they differ)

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

## Pass rules (changes only)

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
