# Design: several crossings in one step, and the zero estimate at the ends of the f64 range

Branch `fix/implicit-in-step-crossings` in `~/w229` (multishoot main 46fe659). Written before the code.

## Premise check

Main still documents the limit: `src/implicit.rs` (module doc, `Crossing`, `WalkOut::crossings`) and README.md say a step
across two zeros of A0 reports none. Item 1 is open.

Item 2, what main already does (read in `src/implicit.rs`, commits a3e403e, f9e9b39, 02d8391, 7c7a0b7, bf2b1d8):

| piece | on main | still missing |
|---|---|---|
| `beta a0` overflows or underflows before the division by `a1` | done (a3e403e, 7c7a0b7): the quotient `beta (a0 / a1)` where the product is not normal | none |
| `x + s l` overflows while the coordinate does not | done (7c7a0b7): halves | none |
| the exponent `rho = 2 a0 a2 / a1^2` where the squares leave the range | done (a2b0205, a3e403e): scaled by one power of two, the quotient form `(a0 / a1)(a2 / a1)` where the products are not normal | the quotient `a0 / a1` itself overflows or underflows when `a0` and `a1` are more than 2^1000 apart (the two answered threads at `src:1144`, `src:1173`) |
| the displacement `s l` of the zero | `s = -beta a0 / a1` is formed in step units, then times `l` | `s` underflows (2^-1100) while `s l` is an `f64`: the scale `l` is applied after the quotient has lost the value. This is the open thread at `src:1260`: scale 2^100, pivot 2^-1000, estimate 2^-1000 off |
| the bracket of a crossing in range | done (f9e9b39, 02d8391): midpoint, backward steps, 2200 bisections, zero midpoints | the sign of A0's series at a bracket end is read from a value that can be +-inf after a partial sum overflowed (a sum that cancels later has the opposite sign) |

## 1. Several sign changes inside one step

A step is `s in [0, hs]`. The series of A0 along the branch in that step is not formed per step (`Recursion::a0_series(kt)` is
O(monomials kt^3) in the lane: three to four times the cost of the recursion), so a cheap screen decides when to form it.

**Stage 1, at `advance`, on every step.** A0 is evaluated in `f64` (leading parts of the series and of the scaled jets, one Horner
per field and per monomial) at `m` interior points `s_i = hs i / (m + 1)`. With the first `form`'s sign at the start, the signs
of the points that read finite and nonzero give `flips`, the number of changes between neighbors, and `last`, the last sign.
`Prev` keeps `flips` and `last` (two numbers: no allocation). Cost on a step with none: `m (3 + M) kt` f64 multiply-adds
(`M` monomials), no allocation, no lane arithmetic. `m` is `WalkOpts::step_samples`, default 8 (0 turns the screen off).
Measured in the report (f64 lane, the digest walks, before and after).

**Stage 2, at the next `form` (and at the end of a `run`).** The sign of the next start, `sg`, completes the sequence:
`total = flips + [last, sg both nonzero and different]`.

| total | what happens |
|---|---|
| 0 | none |
| 1 | the old path, bit for bit: if start and `sg` differ, one crossing located in the whole step `[0, hs]` (so the digests of steps with one change cannot move) |
| >= 2 | form the step's series once (`scratch`, as `locate_crossing` does), read the signs of the series (in the lane) at the same points and at both ends, and locate one crossing in each bracket between neighbors of opposite sign |

The signs of stage 2 are the lane's, not stage 1's `f64` ones: a stage 1 flip that is rounding noise (a tangent zero) is dropped
there. All crossings of a step carry its `step`, in the order of the walk. A bracket that does not close (the series at `hs`
disagrees with `sg`) is a crossing with `located: false` and `x` at the bracket's start, as today (today: the step's start).

What stage 1 cannot see: two zeros closer than `hs / (m + 1)` with no sample between. This is documented as the limit that
replaces "a step across two zeros is not seen". The planted walk has hs = 2 and zeros at s = 0.5 and 1.5.

## 2. The scale through the quotient, and `located: false`

**Zero estimate.** Replace `s = -beta a0 / a1; x = x0 + s l` by the displacement formed with the exponents carried:
`n_v = v 2^-ilog2|v|` for `v` in (beta, a0, a1) (exact), `q = -(n_beta n_a0) / n_a1` (all within a factor 8 of 1), and
`dx = q 2^(e_beta + e_a0 - e_a1 + e_l)` applied in pieces (`mul_pow`, as `sc` already does), `e_l` the exponent of `l` and its
significand (1 except at the 1e-300 floor) multiplied into `q`. No intermediate is formed outside the range unless the result
is: it overflows to infinity (no estimate) or underflows to a value below `x`'s rounding. Where nothing under- or overflows,
scaling by powers of two is exact, so the bits equal today's. The halves for `x0 + dx` where `dx` overflows alone stay.
The exponent's fallback `(a0 / a1)(a2 / a1)` is formed the same way (`2 n_a0 n_a2 / n_a1^2` times `2^(e_a0 + e_a2 - 2 e_a1)`).
`beta` below `f64::MIN_POSITIVE` returns no estimate (a subnormal exponent has lost its bits).

**Never wrong.** Where an estimate is returned it is the lane's precision relative to the value formed from the stored
coefficients; otherwise `WalkOut::zero` is `None`. The sweep (below) checks it against an independent mantissa-and-exponent
reference over exponents of `a0`, `a1`, `a2` and `l` from -1000 to 1000.

**Crossings, the sign of a bracket's end.** The series of A0 is scaled by one power of two (the one of its largest coefficient)
before the bisection: exact, and no partial sum of a Horner at `|s| < 1` can overflow. A value that is still not finite is no
sign (it reads as 0, which the zero-midpoint logic already handles): the crossing is `located: false`. Today `sign(+-inf)` is
taken, and a partial sum that overflowed and cancelled later has the opposite sign: for `A0 = 0.9 MAX (s^2 + s - 1)` the
bisection settles at 0.111, not 0.618, and says `located: true`.

## Controls (feature `mutate`, `ImplicitControl`; each run once and watched failing)

| control | removes | test that must fail |
|---|---|---|
| `NoStepCrossings` | stage 1 (no flips counted: the old path only) | the N = z(z - (x^2 - 1)) walk, f64, dd, qd: 0 crossings instead of 2 |
| `LostScale` | the exponent-carried displacement: `s` formed in step units and times `l` (the legacy code, kept under the feature, as `ProductFirst` and `ProductX` already are) | the 2^-1000 restart and the sweep |
| `RawSign` | the scaling and the finite test of the bracket's end signs | the 0.9 MAX bracket |
| `ProductFirst`, `ProductX`, `DoubleFirst` | unchanged: they restore the legacy code path and must still fire their tests (`zero_numerator_*`, `coordinate_overflow`, `rho_fallback_overflow`) | existing |

Controls without hooks in the library: none needed. `NoStepCrossings` gets its own row in `edge_rows` and in `declared`
(fails none of the six main checks: their steps are short).

## Tests (written before the first run; pass criteria in each doc comment)

- `step_crossings`: N = z(z - (x^2 - 1)) on the branch z = 0 (A0 = 1 - x^2, zeros at -1 and 1), x from -2 to 2, one planned step
  (all coefficients of the series are 0, the planner's step is the interval): two crossings, located within the lane's bar of
  -1 and 1, both in step 1. f64, dd, qd. Also a backward walk (2 to -2), a step with three zeros, and a step with none (no
  crossing, no stage 2).
- `zero_restart`: the scale 2^100 (a step of 2^100 from -2^100 to 0) and pivot 2^-1000 with slope 1: x = -2^-1000 within the bar.
- `zero_sweep`: exponents of a0, a1, l, linear and quadratic A0: estimate within the bar of the reference or `None`; under
  `LostScale` it fails. Includes `a0 / a1` more than 2^1000 apart, where the estimate must be returned.
- `bracket_sign`: 0.9 MAX (s^2 + s - 1) in one step to 0.9: located within the bar of 0.618034 or not located; under
  `RawSign` it fails.
- Existing round-5 checks (`zero_numerator_underflow`, `coordinate_overflow`, `backward_crossing`, `tangent_near_root`, ...) are
  unchanged and must keep passing.

## Existing tests and digests that may change

| item | may change? | why |
|---|---|---|
| `digest_f64`, `digest_dd`, `digest_qd`, `digest_od` (pinned) | no | the cells' crossings are one per step at most (K-B: 1 and sqrt 3 are 0.73 apart, steps hmax 0.3); the displacement and the exponent are unchanged where nothing leaves the range; the folds' estimates are formed without under- or overflow, so scaling by powers of two changes no bit. If one moves, the report says which and why. |
| every test in `tests/implicit.rs` | no edit | new tests are added; none is edited |
| `controls::declared` | one arm added (`NoStepCrossings`, `LostScale`, `RawSign`) because the match is exhaustive | |
| README and module docs | yes | the sentence "a step across two zeros is not seen" goes; the limit of the samples replaces it |

Digests on this machine (x86_64, SSE2) before: f64 b124d44e9758f1a1 / 50775575530f4fa9, dd 75f098e8ac39031e / debfc379074bbd3b,
qd 30db698711068c6c / a0b2a98978b601c8, od 10f1b89a823ad3c3 / 1d9549c94134d037 (log `base_implicit_mutate.log`; equal to the
pinned constants). The dd and qd values of #219's 5513db7 (92ec461781147d77, 75902b0bf76ced2a) were already replaced on main by
`deps: take multidouble 9.0.0` (the dd and qd divides); the f64 and od ones are the same as at 5513db7.
