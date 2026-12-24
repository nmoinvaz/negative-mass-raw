# #293 design, saved 2026-12-24 12:56:19 UTC, before any run of record

### Design (written before any run of record; saved as `DESIGN.md` of the raw folder at the same time)

Development runs came first: the crate against the stored cache of the §5 box and four others, then all 30 boxes (records, flat runs and every
control). They are in `jsonl_dev/` and `results_dev/` of the raw folder, not the runs of record. They matched the stored counts in all 30
boxes, so the thresholds below were not tuned to a failure; two things they changed are named where they occur (a control replaced, five
expected non-fires declared).

**The 30 boxes.** `I126-rpi5/jobs.txt` has 34 lines whose script is `zerilli_zeros.py`. Lines 32 to 61 are the 30 Z boxes: #121's 21
(lines 32 to 52, run on the Windows machine) and #124's nine (lines 53 to 61, on the Pi). Lines 62 to 65 are not boxes: `z_flat` (the §5 box
with `--flat`) and `z_mut_reverse`, `z_mut_nonorm`, `z_mut_lshift` (the §5 box with `--mutate`, which must fail). They have no count of
record, so they are controls of the stored runs and are not recounted as boxes. `z_flat` is used below as a stored flat cache. There is no
`z_rep_l2`: §5's box at l = 2 is `z_p7603_l2`. Each box's log is `I126-rpi5/z_<box>.log` and its cache
`I126-rpi5/cache/zerilli_zeros_cache_<tag>.pkl`; every log ends "all checks passed". The order below is the order of the runs: the pilot first, then
`jobs.txt`'s order.

| # | box (job `z_<box>`) | source | l | eps, omega | region of Re s, Im s | plant | R_z | stored winding | stored planted | stored max step | stored min abs Z | stored points |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | n1_l6 | #124 | 6 | -1, 0.7603 | [0.0001, 0.1] x [-0.23, 0.23] (symmetric) | 0.0005+0.12i | 1600074.1 | +0.0000 | +2 of 2 | 0.11 | 1.94e+00 | 73 |
| 2 | p7603_l2 | #121 | 2 | -1, 0.7603 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 874.1 | +0.0000 | +2 of 2 | 0.36 | 5.59e-01 | 71 |
| 3 | p7603_l3 | #121 | 3 | -1, 0.7603 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1074.1 | +0.0000 | +2 of 2 | 0.29 | 5.59e-01 | 67 |
| 4 | c075_l2 | #121 | 2 | +1, 0.75 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 873.8 | +0.0000 | +2 of 2 | 0.36 | 5.59e-01 | 67 |
| 5 | p070_l2 | #121 | 2 | -1, 0.7 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 873.0 | -0.0000 | +2 of 2 | 0.36 | 5.59e-01 | 67 |
| 6 | p070_l3 | #121 | 3 | -1, 0.7 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1073.0 | +0.0000 | +2 of 2 | 0.28 | 5.59e-01 | 67 |
| 7 | p085_l2 | #121 | 2 | -1, 0.85 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 877.9 | -0.0000 | +2 of 2 | 0.38 | 5.59e-01 | 67 |
| 8 | p085_l3 | #121 | 3 | -1, 0.85 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1077.9 | +0.0000 | +2 of 2 | 0.32 | 5.59e-01 | 67 |
| 9 | n1_l2 | #121 | 2 | -1, 0.7603 | [0.0001, 0.1] x [-0.23, 0.23] (symmetric) | 0.0005+0.12i | 800074.1 | -0.0000 | +2 of 2 | 0.23 | 2.04e+00 | 73 |
| 10 | n1_l3 | #121 | 3 | -1, 0.7603 | [0.0001, 0.1] x [-0.23, 0.23] (symmetric) | 0.0005+0.12i | 1000074.1 | -0.0000 | +2 of 2 | 0.22 | 2.07e+00 | 74 |
| 11 | s1_l2 | #121 | 2 | -1, 0.7603 | [0.03, 0.1] x [-2.5, 2.5] (symmetric) | 0.04+0.25i | 2740.8 | -0.0000 | +2 of 2 | 0.36 | 6.32e-01 | 83 |
| 12 | s1_l3 | #121 | 3 | -1, 0.7603 | [0.03, 0.1] x [-2.5, 2.5] (symmetric) | 0.04+0.25i | 3407.4 | +0.0000 | +2 of 2 | 0.35 | 6.33e-01 | 81 |
| 13 | h1_l2 | #121 | 2 | -1, 0.7603 | [0.1, 2.0] x [2.5, 6.0] | 0.3+2.7i | 106.1 | -0.0000 | +1 of 1 | 0.04 | 3.98e-01 | 89 |
| 14 | h1_l3 | #121 | 3 | -1, 0.7603 | [0.1, 2.0] x [2.5, 6.0] | 0.3+2.7i | 114.1 | -0.0000 | +1 of 1 | 0.04 | 3.98e-01 | 89 |
| 15 | t1_z1 | #121 | 2 | -1, 0.7603 | [0.02, 0.1] x [0.15, 0.33] | 0.03+0.25i | 602.8 | +0.0000 | +1 of 1 | 0.04 | 1.73e+00 | 88 |
| 16 | t1_z2 | #121 | 2 | -1, 0.7603 | [0.02, 0.1] x [0.15, 0.33] | 0.03+0.25i | 1131.4 (zfac 2) | +0.0000 | +1 of 1 | 0.04 | 1.73e+00 | 88 |
| 17 | t2_z1 | #121 | 2 | -1, 0.7603 | [0.02, 0.1] x [1.68, 1.84] | 0.03+1.77i | 121.7 | -0.0000 | +1 of 1 | 0.00 | 7.37e-01 | 86 |
| 18 | t2_z2 | #121 | 2 | -1, 0.7603 | [0.02, 0.1] x [1.68, 1.84] | 0.03+1.77i | 169.3 (zfac 2) | +0.0000 | +1 of 1 | 0.00 | 7.37e-01 | 86 |
| 19 | s2_l2 | #121 | 2 | -1, 0.7603 | [0.01, 0.03] x [-2.5, 2.5] (symmetric) | 0.015+0.25i | 8074.1 | +0.0000 | +2 of 2 | 0.31 | 6.33e-01 | 93 |
| 20 | h2_l2 | #121 | 2 | -1, 0.7603 | [0.1, 2.0] x [6.0, 10.0] | 0.3+6.2i | 87.4 | +0.0000 | +1 of 1 | 0.02 | 3.13e-01 | 90 |
| 21 | s3_l2 | #121 | 2 | -1, 0.7603 | [0.03, 0.1] x [2.5, 6.0] | 0.05+3.0i | 106.1 | +0.0000 | +1 of 1 | 0.00 | 4.08e-01 | 99 |
| 22 | s3_l3 | #121 | 3 | -1, 0.7603 | [0.03, 0.1] x [2.5, 6.0] | 0.05+3.0i | 114.1 | +0.0000 | +1 of 1 | 0.00 | 4.08e-01 | 99 |
| 23 | rep_l4 | #124 | 4 | -1, 0.7603 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1274.1 | +0.0000 | +2 of 2 | 0.27 | 5.59e-01 | 67 |
| 24 | s1_l4 | #124 | 4 | -1, 0.7603 | [0.03, 0.1] x [-2.5, 2.5] (symmetric) | 0.04+0.25i | 4074.1 | +0.0000 | +2 of 2 | 0.27 | 6.33e-01 | 82 |
| 25 | n1_l4 | #124 | 4 | -1, 0.7603 | [0.0001, 0.1] x [-0.23, 0.23] (symmetric) | 0.0005+0.12i | 1200074.1 | +0.0000 | +2 of 2 | 0.22 | 2.10e+00 | 73 |
| 26 | rep_l5 | #124 | 5 | -1, 0.7603 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1474.1 | -0.0000 | +2 of 2 | 0.26 | 5.59e-01 | 67 |
| 27 | s1_l5 | #124 | 5 | -1, 0.7603 | [0.03, 0.1] x [-2.5, 2.5] (symmetric) | 0.04+0.25i | 4740.8 | +0.0000 | +2 of 2 | 0.27 | 6.34e-01 | 82 |
| 28 | n1_l5 | #124 | 5 | -1, 0.7603 | [0.0001, 0.1] x [-0.23, 0.23] (symmetric) | 0.0005+0.12i | 1400074.1 | -0.0000 | +2 of 2 | 0.22 | 2.09e+00 | 73 |
| 29 | rep_l6 | #124 | 6 | -1, 0.7603 | [0.1, 2.0] x [-2.5, 2.5] (symmetric) | 0.3+1.76i | 1674.1 | +0.0000 | +2 of 2 | 0.34 | 5.59e-01 | 65 |
| 30 | s1_l6 | #124 | 6 | -1, 0.7603 | [0.03, 0.1] x [-2.5, 2.5] (symmetric) | 0.04+0.25i | 5407.4 | +0.0000 | +2 of 2 | 0.37 | 6.34e-01 | 81 |

**What the crate must give.** `zserve` (new, `src/zserve.rs`, feature `complex`; `zs` is its list form) integrates the system of
`zerilli_zeros.py` in the WKB-scaled variables y = (Z, f Z') exp(Psi), dy1/dr = (y2 + k y1)/f, dy2/dr = ((s^2 + V) y1 + k y2)/f, k = sqrt(s^2 + V)
(principal branch), from the box's R_z (a float the driver computes with `zerilli_zeros.py`'s rule and passes) with y(R_z) = (k^(-1/2), -k^(1/2)),
inward to r_m. It returns y1(r_m), the function the counter counts, and q = y2/y1. It adds one module and two dispatch lines to `main.rs` and makes `zerilli_v` and `lam_l` of
`polar.rs` public; nothing else in the crate changes, and the library crates are not touched. M_ext is the crate's own star at r_m (from `pc`
and `zc` of #274's `stars.json`, the crate's shooting), so it agrees with the scipy path's only as far as the two stars do (5e-13 at the §5 box).

**Stiffness.** The other solution decays inward as exp(2 Psi), so the system is stiff, and scipy used Radau (order 5, implicit). The crate is
explicit: a Taylor series of order 30 in r about each step's start, whose coefficients come from the series of 1/f, V and k = sqrt(s^2 + V)
(`ser.rs`) and a convolution recurrence for y; the step h is the largest with |y_k| h^k <= tol |y_0| for k = 29 and 30 in each component
(tol 2.2e-14 on the f64 lane) and h <= x0/2, as `polar::zerilli_q`. A rounding error seeded in the decaying mode is multiplied by the truncated
series of exp(-2 k h), which stays below 1 only for 2 k h below about 14 at order 30; the coefficient rule enforces that bound, so the step is
about 7/k and the step count grows as the integral of k/f. The method is therefore stable by step restriction, not by implicit
damping, and it costs steps in place of Radau's linear solves. Predicted cost: steps about 2 Psi / 14 with Psi = int k/f dr, 40 to 60 microseconds
per step on the f64 lane. In development: 17 to 64227 steps per point and 0.1 ms to 0.7 s per point (largest R_z, n1_l6: 85 points in 34 s), 136 s
for the 30 boxes. 

**What is shared and what is not.** Shared with the stored path: the system, the start, R_z, the potential's formula (transcribed again, in Rust),
the box definitions, and the counter (a copy of winding2's, as in #274). Not shared: the integrator (Taylor series, explicit, order 30, f64 against
Radau at rtol 1e-11), the arithmetic, and M_ext (the crate's star). A mistake in the system itself, or in the WKB start, would be in both; the
flat run is the planted check for it (the potential's M terms are checked by the stored values only).

**Planted truth, before the real boxes.**

| id | case | pass rule (written before) | control |
|---|---|---|---|
| F1 | `flat=1`: M = 0 on all 30 boxes (the box's own R_z, region, plant). Z = r k_l(s r) exactly | count 0 within 0.05; the plant returned within 0.05 of the stored expectation; every step under 0.45 rad; q = y2/y1 at three contour points (10, 50 and 90 percent of the perimeter) equal to 1/r_m + s k_l'(s r_m)/k_l(s r_m) (scipy `spherical_kn`, complex argument) to 1e-8 relative (FLATQ); REAL | `flat_zlshift` (l + 1 in the potential): FLATQ must fail on every box. `flat_reverse` (contour reversed): COUNT must fail on every box |
| F2 | the stored `z_flat` cache (the §5 box, 67 points) against the crate's flat y1 | modulus within 1e-6 at every point | covered by F1's controls |
| P1 | the box's own plant: Z (s - s0)(s - conj s0) (symmetric boxes) or Z (s - s0) (upper boxes) | the count rises by 2 or 1 within 0.05, as stored | `misplant`, `reverse`, `wrongdouble`, `onesided` below |

The flat q is exact only up to the start error of the WKB data at R_z; in a box close to the axis (Re s = 0.02, Im s about 1.8) the unwanted mode is
damped by only exp(-2 Re k (R_z - r_m)), about e^-4, and the error reaches 5e-9 (t2_z1, development). The stored path starts the same way, so it does
not enter the comparison with the stored values; the bar stays at 1e-8.

**Checks of each box (every one can fail).**

| id | check | pass rule |
|---|---|---|
| INPUT | the inputs of the crate run equal the stored run's | R_z within 0.051 and r_m within 0.0051 of the log's; the crate's M_ext within 5.1e-7 of the log's Mext (6 decimals) |
| STORED | the counter on the stored cache alone | winding within 0.05 of the log's, the planted check passes, no point asked that the cache lacks; max steps, min abs Z and the planted max step equal the log's as printed; the cache holds at least the log's count of points |
| REAL | symmetric box: y1 at (x0, 0) and (x1, 0) | real (imaginary part exactly 0) and of one sign, as `zerilli_zeros.py`'s count check |
| VALUE | acceptance 1, modulus | the crate's y1 against the stored one at every stored point (not only the asked ones): |y_crate/y_stored - 1| <= 1e-6 |
| COUNT | acceptance 2 | the counter with the crate (guard all, as stored): winding within 0.05 of the stored one; planted difference within 0.05 of the stored expectation; every phase step under 0.45 rad |
| MARGIN | acceptance 1, phase against the counter's margin | the smallest distance of any compared quantity from its threshold (0.4, 0.4 and 0.1 rad), without and with the plant, is at least 10 E, E = max(1e-9 rad, the largest arg(crate/stored) over the stored points) |

MARGIN is #274's rule with its floor changed. #274's floor 3.1e-6 rad was the stored D caches' measured phase error at l = 6. No such
measurement exists for Z, and the stored Z caches come from Radau at rtol 1e-11, so the floor is set at 1e-9 rad, 25 times the largest
disagreement of the development runs (4.3e-11 rad), and E is the measured disagreement when that is larger. The margin of the count
is a property of the stored values (the counter on them), so the rule says: an evaluator whose phase error is a tenth of the margin or less
cannot have moved a threshold-compared quantity across it. Recorded, not checked: points asked against stored, min abs Z, the walls, the steps.

**Controls (each run alone on all 30 boxes, exit 1; effects as computed in the development runs on the 30 boxes).** The evaluator controls
run the mutated crate at eight stored points per box and must fail VALUE or MARGIN; the counter's own controls must fail COUNT and STORED.
A control that does not fire where it is declared to is reported as a discrepancy and exits 1; the declared non-fires below are listed
in the output and do not.

| control | what it does | target | declared effect over the 30 boxes (smallest ... largest) | declared not to fire |
|---|---|---|---|---|
| `reverse` | contour reversed | COUNT, STORED | planted difference off the expectation by 2 to 4 | none |
| `wrongdouble` | the symmetric doubling flipped | COUNT, STORED | off by 1 | none |
| `misplant` | the plant moved outside the box | COUNT, STORED | off by 1 to 2 | none |
| `onesided` | the plant's conjugate factor dropped | COUNT, STORED | off by 0.0254 to 0.2805 (tolerance 0.05); identity in the 9 upper boxes | `s2_l2` (+1.9746 of 2: the box is 0.02 wide in Re s; #274 saw the same) |
| `zlshift` | l + 1 in the potential | VALUE, MARGIN | modulus 7.2e-5 to 0.22 (bar 1e-6) | none |
| `zksign` | k -> -k in the system | VALUE, MARGIN | modulus 1.3e7 to 1.6e294 | none |
| `znonorm` | y = (1, -k) at a start radius that depends on s (the stored `--mutate=nonorm`) | VALUE, MARGIN | modulus 0.36 to 2.2, phase 0.75 to 0.79 rad | none |
| `zrz_near` | the start at r_m + 1 in place of R_z | VALUE, MARGIN | modulus 2.2e-7 to 0.14 | `h2_l2` (|s| >= 6: the WKB start is already accurate at r_m + 1, 2.2e-7) |
| `zstart_sign` | y2 = +k^(1/2) at the start | VALUE, MARGIN | modulus 1 (the other solution) | none |
| `mext0` | M_ext = 0 in the integration | VALUE, MARGIN | modulus 1.7e-7 to 7.6e-4 | `h1_l2`, `h2_l2`, `s3_l2` (9.9e-7, 1.7e-7, 1.0e-6: y1 at large Im s hardly depends on M) |
| `star_eps` | the star shot with eps flipped | VALUE, MARGIN | modulus 1.8e-5 to 0.11; the crate stops on one box, counted as fired | none |
| `rz_scale` | R_z computed with R_z - r_m scaled by 1.01 | INPUT | R_z off the log's by 0.7 to 16000 (tolerance 0.051) | none |
| `flat_zlshift`, `flat_reverse` | F1's controls | FLATQ; COUNT | q off by 1.4e-4 to 0.95; plant off by 2 to 4 | none |

The first development control set had `zrz_shift` (R_z + 1). It did not fire on any of five boxes (6e-13): y1(r_m) does not depend on R_z beyond
the start's error, as the docstring of `zerilli_zeros.py --axis` says. It is replaced by `zrz_near` and `zstart_sign` and is not run.

**Order, time and the two kinds of "not run".** The boxes run in the order of the table (the pilot n1_l6 first: the largest R_z, 1.6e6, and the
slowest point in development), one crate process per box, nice 10, at most 2 processes at a time (one for the records and the flat runs, one for the controls),
results written per box and kept on a rerun. A box has 1200 s of wall time (the evaluations of the counter, the stored points, the real axis and
the eight control points); a box over it is **not run: time** and the boxes after it still run. A box where the crate stops (a panic, a series that
does not converge, a process that ends) or whose inputs the crate cannot take is **not run: cannot evaluate**, with the exception text. The two
lists stay apart in the output. The pilot has the same 1200 s stop; development took 34 s, so the pilot is expected to finish.

**Not done (scope).** The dd and qd lanes of `zserve` exist (the code is generic) and are not part of the acceptance; the axis form (`--axis`) is not
ported, so nothing here counts a box that crosses Re s = 0 (there is none in the 30). The `holo` and `column` checks of `zerilli_zeros.py` are not
repeated: VALUE against the stored values at every point stands in for them.
