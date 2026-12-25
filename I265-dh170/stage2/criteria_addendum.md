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
