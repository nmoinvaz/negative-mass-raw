# I265-dh170 stage 2: addendum to criteria.md, written after the first run of the planted tests

The first run (`runs/first_run_5e86faf_parent_default.log`, tests as written from `criteria.md`) passed T1, T3a, T3b in f64
and dd, T4, T5, T6, T6b, T7 and the two panic tests, and missed three criteria. Each cause was found before any change.

## 1. T2's bar is the wrong quantity (needs approval)

`criteria.md` T2 bars the relative error of every shifted coefficient at 1e-27 (dd) and 1e-56 (qd). `Table::shifted` shifts a
truncated series of nb terms: the coefficient of order k loses the terms of order nb and up, so at the high orders its relative
error is O(1) after any shift that is not zero, in any table. A plain step shows it: `lookups_on_a_plain_step_return`
(dd, x0 = 1, a plain step, no scaling) misses the same bar at order 10, with a worst coefficient error of 4.9e-1.

The repository's own check of the lookup is C1 (`tests/table.rs` header, written before this task): the polynomial sum_k c_k h^k
against the function, relative to sum_k |c_k| h^k, at most 10 tail, for h = u 0.7 w. T2 as run uses C1 in the scaled variable
(`t = h 2^-q`), bar 10 tail (1e-24 dd, 1e-54 qd). That bar is looser than the 1e-27 as a number and is the bar the same lookup is
held to on plain steps; it is proposed here and **not yet approved**. Nothing else in T2 changed (q equals `Table::scale`, q not 0,
`shifted` panics on the step, the accepted rung is the predicted one).

| point | lane | q | C1 | coefficient error (informational) |
|---|---|---|---|---|
| plain step 6, x0 = 1 | dd | 0 | 7.2e-31 | 4.9e-1 |
| T2a x0 = 5 - 1e-12 | dd | -43 | 5.6e-32 | 3.5e-1 |
| T2a x0 = 5 - 3e-14 | dd | -49 | 3.9e-34 | 6.9e-33 |
| T2a x0 = 5 - 1e-12 | qd | -44 | 2.5e-60 | 8.2e-1 |
| T2a x0 = 5 - 3e-14 | qd | -49 | 1.6e-67 | 2.0e-65 |
| T2b start (accepted rung -15) | dd | -15 | 1.8e-32 | 1.4e-32 |
| T2b start, qd (accepted rung -14, 0.003 decades below overflow) | qd | -14 | 6.5e-67 | 3.1e-65 |
| T2b start + 1/4 len | qd | -14 | 1.9e-66 | 6.0e-1 |
| T2b start + 1/2 len | qd | -14 | 6.8e-64 | 1.5 |
| T2b start + 3/4 len | qd | -14 | 1.1e-61 | 3.0 |
| T2b last f64 before the end | qd | -14 | 1.2e-59 | 6.2 |

The accepted rungs are the predicted ones: -15 in dd (ladder 2, -15) and -14 in qd (ladder 2, -6, -14).

## 2. T2b in dd has one distinct point

dd's step 0 from 5 + 24 ulp is 8.9e-16 long (one ulp at 5), so t = 1/4, 1/2, 3/4 and the last f64 before the end round to the
start or to the step's end, which is in step 1. The test keeps the distinct points inside step 0 (dd: the start alone; qd: five)
and sweeps h to 0.7 w from each. Nothing is loosened: the points are those the criteria name, where they exist.

## 3. T3b's stored parts in qd are bit-equal only where no part's product underflows

`criteria.md` T3(b): stored parts equal plain parts times 2^(q k), bit for bit. In qd, PA and PF have coefficients whose scaled
low part is below f64's normal range (PA: 826, PF: 778 coefficients; f64 and dd: none). The lane's renormalization then carries
a rounding into the part above, which is still normal (one case: 1.3367773794922551e-307 against the part-wise product). The
test keeps bit equality for every coefficient with no underflowing part, and for the others requires the value to agree within
2^-1070 (16 times the smallest subnormal). Step points and widths stay bit-equal in every cell.

## Fire-set correction for `ShiftNoExponent` in T2b dd (declared before any control ran, 2026-12-25)

`criteria.md` declares `ShiftNoExponent` firing T2a and T2b in dd and qd. T2b dd has one distinct point (step 0 is one ulp long;
the coordinator accepted this on #265), the start of the step, where `delta` is 0. The control shifts by `delta` where
the library shifts by `delta 2^-q`, and both are 0 there, so the control cannot fire in T2b dd. The declared set is now:

| control | test | fires in | silent in |
|---|---|---|---|
| `ShiftNoExponent` | T2a | dd, qd | |
| `ShiftNoExponent` | T2b | qd | dd (one point, `delta` = 0) |

T2a dd still fires it, at x0 = 5 - 1e-12 and 5 - 3e-14, inside the step. The other fire sets are as in `criteria.md`.

The T3b exemption (a stored part whose scaled value is subnormal, compared within 2^-1070) gets its own planted check on
the comparison: a difference of 2^-1060 on such a coefficient must be rejected and one of 2^-1073 accepted. The comparison is
a function of two part lists, `underflow_matches`, tested on planted values.

## Discrepancy: `CapUnscaled` fires in all 21 cells, not 14 (found at the first control run, 2026-12-25)

`criteria.md` declared `CapUnscaled` silent in 7 cells (f64: PB PP; dd: PB PP; qd: PB PD PP) and firing in 14. Run on T3b's
always-scaled wrapper (`runs/mutate_default_101118e.log`), it fires in all 21. The 14 declared-fire cells fire as a build error ("no step
from x moves it": the steps shrink toward the path's end until none moves; f64 4 of 6, dd 5 of 7, qd 5 of 8 cells fire so).
The 7 declared-silent cells fire as one step with a different width: PB, PP in f64 and dd; PB, PD, PP in qd.

Cause: the declared predicate ("step i changes iff q < 0 and width(i) > limit 2^q / fraction") covers only the q < 0 branch.
With q > 0 the scaled cap `cap 2^-q` is tighter than the unscaled `cap`, so a cap-bound step comes out up to 2^q too wide.
`runs/cap_unscaled_q_sign_probe.log` counts the always-scaled table's steps by the sign of q: the seven declared-silent cells
are exactly the cells with no step of q < 0 (and at least one of q > 0), and the control reaches them through those steps
(PP f64: width 19.33 against 9.67, the factor 2^q with q = 1). The library's control does what its doc says; the prediction
missed a branch. Nothing was loosened: the test now asserts that the control fires in every cell, and the same wrapper
without the control passes T3b in all 21 (so each cell is silent without it and fires with it).

## Review fixes at 476cdd9 (2026-12-25): two planted checks, written and failed on the unfixed code first

The review bot's two threads on PR #141 are each a case the stored tests did not reach. Each got a planted test with its pass
criterion in the test's doc comment, run on the unfixed code (`runs/t8_t9_before_fix_476cdd9.log`: both fail) before the change.

| test | planted case | passes iff | unfixed code |
|---|---|---|---|
| T8 | `2^1100 x` on [0, 2^-100], nb 3, `last` 1, `fraction` 2^-1074: the scaled cap is 2^1074 at the first rung (q = -100) | `Ok`, one step, bounds (0, 2^-100), the same as at `fraction` 0.3 | `Stall` at 1.7e-39 (the cap is clamped to `f64::MAX` in the scaled variable, so the width is shorter than the cap the rule leaves) |
| T9 | `M (4 x^2 - 2 x)`, `M` = `f64::MAX`, nb 4, one step to 0.875 (q = -1), shifted to 0.75 | `shifted_scaled` one order: order 0 within 1e-15 of 0.75 `M`; two orders: order 1 (2 `M`) infinite; `shifted` of one order equal | order 0 is infinite: the product `1.5 M` of the first Horner step overflows before the cancellation |

Controls (feature `mutate`), declared before the runs:

| control | fires in | silent in |
|---|---|---|
| `NoCapShift` | T8 | T1 dd/qd, T5 qd, T6 qd (their scaled caps are in range) |
| `ShiftNoRescale` | T9 | T2a dd, T2b qd (their shifts are finite) |

Neither fix changes a step or a coefficient of an existing test: the cap shift is 0 where the scaled cap is below 2^1000, and the
retry of a shift replaces only entries that were not finite. The 21 `DIGESTS` cells, the C3 step lists and `ph_uncapped_digest_*`
must be bit-identical to the run at 476cdd9, on default, `portable` and `+avx2,+fma`.

The doc of `Table::shifted_scaled` said "the coefficients of a scaled step stay finite where `shifted` panics"; that over-claimed,
since a value in the scaled variable can itself be beyond `f64`'s range (T9, two orders). It now says so.

## Review fix at 665ed68 (2026-12-25): a third planted check, written and failed on the unfixed code first

The review bot's third thread on PR #141 (src/table.rs, the step taken from a width) is a case T8 and T9 did not reach: the
physical width `w_s 2^qw` of a scaled step is beyond `f64`'s range, so `fraction * w` is infinite and `.min(limit)` takes the whole
limit. The planted test ran on the unfixed code first (`runs/t10_before_fix_665ed68.log`: fails).

| test | planted case | passes iff | unfixed code |
|---|---|---|---|
| T10 | `2^1100 t + 2^70 t^2` (any point), nb 3, `last` 1, `tail` 0.5, `fraction` 2^-1074, path [0, 2^-40]: the width is 2^1030, the step 2^-44 | `Ok`, 16 or 17 steps, the first step 2^-44 to 1e-9 relative, none longer | `Ok`, 1 step of the whole path (16 times 2^-44), stored width infinite |

Control (feature `mutate`), declared before the run:

| control | fires in | silent in |
|---|---|---|
| `NoStepScale` | T10 | T8, T1 dd/qd, T5 qd, T6 qd (their widths are inside `f64`'s range) |

The split is taken only where the physical width is not finite, so every existing step is the former `(fraction * w).min(limit)`
bit for bit: the 21 `DIGESTS` cells, the C3 step lists and `ph_uncapped_digest_*` must be bit-identical to the run at 665ed68, on
default, `portable` and `+avx2,+fma`. The stored width of such a step is infinite (documented on `Table::width`).

Not changed, and reported: a scaled step with `q >= 25` where `limit / fraction` is itself beyond `f64`'s range keeps a clamped cap
(`cap_shift` is 0). A pole source does not reach it: scaling up makes its coefficients larger, so its plain series is not finite
where the scaled one would be. No test reaches it; it is a stated corner, not a proved one.
