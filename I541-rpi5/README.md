# I541-rpi5: mini-star background good to 1e-13, binary128 l = 3 replicates on it, #6's l = 3 reference with a spread

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/541 (continues #532). Code: branch `wip/i541-background` of
nmoinvaz/negative-mass, `phase2/nonradial/indep_bg541.py` (star solver), `indep_bg541_check.py` (acceptance checks);
#532's `indep_moment532_quad.py` and #6's `polish_zero.py` / `polar_solver.py` are used unchanged. Copies of the scripts
run are in `scripts/`. Every run is a log in `logs/<tag>.log` (first line: UTC time, commit, command; last line: exit code);
no log is overwritten. Background files of record are in `data/`. Prose is wrapped at about 120 characters.

Stages: part 1 (the background), part 2 (binary128 replicates of s_3a at L = 70, 80), part 3 (#6's own solver on the
faithful background, an L ladder, REF with its spread). This file declares each stage's checks before its runs of record;
the stage 2 and 3 sections are added, and committed, before their first run of record.

## Part 1. The background

### What was built

The mini boson star (omega = 0.853087, Q = 8 pi, Lambda = mu = 0, the variables (psi = ln phi, u = psi', m, nu) of
`indep_star529_gen.py`'s ODEs) solved on [r0 = 1e-3, R] by multi-domain Chebyshev-Lobatto collocation: P equal panels
of width hp, order p, ODE rows at every node but the first of a panel, continuity rows at the interfaces. The residual
is evaluated in binary128 (numpy longdouble on aarch64) and the Newton step uses a double-precision sparse LU, so the
converged answer is the exact solution of the discrete system and the remaining error is truncation, which is spectral
in p. The left rows are the fourth-order central series in (psi_c, nu_c) (two unknowns, error O(r0^6)); the right rows
are u(R) = -k + c1/R + c2/R^2 (`indep_polar501_bg.tail_coef`, 'true2', M = m(R)) and nu(R) = ln(1 - 2 m(R) / R). The
dense output is the collocation polynomial and the exact ODE derivative at 75001 (R = 120) or 90001 (R = 150) nodes
(spacing 5e-4 for r < 10, 2e-3 beyond, rounded to double), written as an `OwnBG` file (keys x, y, yp, par, and an extra
key `meta` that `OwnBG.load` ignores), so `--bgfile` of #532's script loads it.

What the old backgrounds were: #532's `minibs_R130.npz`, `minibs_R150.npz` are `scipy.solve_bvp` solutions at tolerance
about 1e-10; they differ from each other by 7.8e-12 (A) and 4.7e-12 (u).

### Findings during development (reported, not fixed quietly)

- The generated ODE file writes its rationals as Python quotients (`1/24`), which are rounded doubles: a relative error
  5.6e-17 in m' when the file is evaluated in binary128. `indep_bg541.ld_module()` re-executes the unchanged source with
  each `n/m` replaced by `(_ONE*n/m)`, `_ONE` = binary128 1 (`GQ`). The file itself is not changed.
- The first rhs check compared the generated ODEs with `indep_polar501_bg.rhs_psi` in double and found 1.4e-11 in nu. The
  cause is rounding of (B - 1)/r at small r in `rhs_psi`; both agree in binary128 to 1.1e-29. The double comparison is
  kept as information; the bar is on the binary128 comparison (R1 below).
- The planted check at panel width 0.5 fails its bar (nu 8.3e-13): the 2 m / r^2 term amplifies the truncation error of
  the first panel. Width 0.25 gives 5e-17. The bar was not changed; width 0.5 is the mutation `coarse` of MMS.
- The Hermite midpoint error of the dense output at spacing 1e-3 was 7.4e-14 (marginal); the graded spacing above gives
  7.1e-15 in the planted check, and the stricter bar 1e-14 was set on that.
- p and hp variation of the physical solution: see the table below. The discretization error is below the double
  rounding of the dense output.

Development convergence study (`dev/dev_convergence.log`, produced by `scripts/dev_convergence.sh`; numbers quoted
from the first, identical, run): all builds converge in 3 to 5 Newton steps from #532's R130 profile, in 1 to 3 s.

| pair | max abs difference in A, B, u, F2 on [0.01, 90] |
|---|---|
| R120 p16 hp0.25 vs R120 p20 hp0.25 | 0 (bit for bit; M differs at 4e-29 in binary128) |
| R120 p16 hp0.25 vs R120 p16 hp0.20 | 0 (bit for bit) |
| R120 p16 hp0.25 vs R150 p16 hp0.25 | 3.3e-16 (u at r = 35), A 2.2e-16, B 2.2e-16, F2 1.2e-17; F2 relative 2.9e-14 |
| R120 p16 hp0.25 vs R150 p20 hp0.20 | the same as the line above |
| R120 p16 hp0.25 vs old R130 (#532) | 7.8e-12 (u), A 5.9e-12, B 6.5e-12, F2 1.7e-13; F2 relative 1.7e-10; M differs by 2.5e-13 |
| R120 p16 hp0.25 vs old R150 (#532) | 8.6e-12 (u), A 6.0e-12, B 7.2e-12, F2 1.9e-13; F2 relative 1.9e-10; M differs by 2.7e-13 |

The records use R = 120 (p = 16, hp = 0.25) and R = 150 (p = 20, hp = 0.20), so B13 compares two radii and two
discretizations at once.

### Declared checks, bars and mutations, part 1

All bars were written before the logs of record. "dev" is the effect found in a development run of the same code.
A mutation run must exit 1 (its check prints FAIL); a check run must exit 0. `indep_bg541.py` modes: build, mms, rhs;
`indep_bg541_check.py` options: `--b13 A B`, `--e FILE [--e5]`, `--mutate=NAME`, `--info`.

| id | check (tags `p1_...`) | bar (pass) | mutation, expected effect (dev result) |
|---|---|---|---|
| B13 | `b13`: max abs difference of A, B, u, F2 of `bg541_R120` and `bg541_R150` on `np.linspace(0.01, 90, 40001)` | <= 1e-13 | `b13_shiftA`, `_shiftB`, `_shiftu`, `_shiftF2`: 1e-12 added to that output of the second background: each B13 = 1.0e-12, FAIL (dev) |
| B13r | same call: max relative |F2_a / F2_b - 1| on [0.01, 60] | <= 1e-12 | `b13_shiftpsi`: 1e-12 added to the stored psi of the second background: B13 1.2e-14 (not caught: F2 is 6e-3 at most), B13r 2.0e-12 FAIL (dev); `b13_shiftF2` also fails it |
| E1 | `e_R120`, `e_R150`: stored y and yp against `indep_polar501_bg.rhs_psi` in binary128 (the ODEs written independently of the solver's generated file), relative with floor 1e-3, per component | <= 1e-12 | `e_R120_q`: Q -> -Q, E1 2.5 FAIL (dev) |
| E2 | same: Hermite error bound h^4 / 384 \|y''''\| (y'''' from the third divided difference of the stored yp) for psi, u, m, nu and B = 1/(1 - 2m/r) at r >= 0.01 | <= 1e-14 | `e_R120_thin`: every 8th node kept: 7.3e-13 FAIL (dev) |
| E3 | same: an independent IVP (scipy DOP853, rtol 1e-13, atol 1e-16) from the stored state at r0 against the stored y at every 50th node on r0 <= r <= 6 | <= 1e-10 | `e_R120_w`: omega x (1 + 1e-9) in the IVP: 6.3e-8 FAIL (dev) |
| E4 | same: m(R) - m(r0) against the integral of 0.5 Q r^2 rho (composite 4-point Gauss-Legendre on the stored intervals, the Hermite spline for A, B, u, F2) | <= 1e-13 | `e_R120_rho`: the potential term dropped from rho: 2.7e-1 FAIL (dev) |
| E5 | `e_R120` with `--e5`: M against #6's own star (`mini_bs.star_from_shoot(0.08, R = 120)` then three `background.solve_star` passes at 0.853087; its BVP tolerance is 1e-9) | <= 1e-10 | `e_R120_w5`: #6's star at 0.853088: 9.4e-10 FAIL (dev); the unmutated difference is 4.6e-12 (dev) |
| MMS | `mms`: planted truth, the solver on Y' = f(Y) + s with an analytic Y* (psi = -2 - k sqrt(1 + r^2), u, m, nu closed forms) and s = Y*' - f(Y*), Dirichlet rows from Y*, R = 60, p = 16, hp = 0.25: max error at the nodes, at the dense nodes, and of the Hermite spline at the midpoints | <= 1e-14 (nodes 5.2e-17, Hermite midpoints 7.1e-15 in dev) | `mms_nosrc` (source dropped) 1.07; `mms_hscale` (one panel's derivative x (1 + 1e-6)) 1.2e-7; `mms_bcl` (left m row shifted by 1e-12) 1.3e-9; `mms_qrel` (Q x (1 + 1e-12) in the equations, not in the source) 5.0e-13; `mms_double` (residual in double) 1.2e-13; `mms_coarse` (`--hp 0.5`) 8.3e-13: each FAIL (dev) |
| R1 | `rhs`: the generated ODEs (binary128 rationals) against `rhs_psi` at random points of the star, binary128 | relative <= 1e-24 (dev 1.1e-29; double comparison 1.4e-11, information) | `rhs_q` (Q -> -Q on the generated side) 7.6e2, `rhs_w` (omega x 1.0001) 2.2e-1: FAIL (dev) |
| I1 | `info_old130`, `info_old150`: B13 numbers of the new R120 against #532's R130 and R150 (information, exit 0) and `info_old150_new150` (new R150 against old R150) | printed, no bar | none |

What the checks share. E1 and R1 use `rhs_psi` of `indep_polar501_bg.py`, which shares no code with the solver's
generated ODE file; both state the same model (the equations, Q = 8 pi, omega). E3 shares the stored initial state of
the star at r0. E4 shares the model through rho and the stored m. E5 uses #6's own code with its own BVP solver and
shares the physical statement (mini star, omega = 0.853087) only. The published value M = 0.63300 / m (Macedo, Pani,
Cardoso and Crispino 2013, as quoted in `mini_bs.py`) agrees to its five digits: M = 0.633000843.
An error bar in this part is the difference of two builds (radius and discretization) and of independent solvers; it is
not a rigorous enclosure.

### Part 1 results of record

Produced by `scripts/p1_table.py` from `logs/p1_*.log` (each log's last line is its exit code). Backgrounds of record:
`data/bg541_R120.npz` (R = 120, p = 16, hp = 0.25, 75001 nodes) and `data/bg541_R150.npz` (R = 150, p = 20, hp = 0.2,
90001 nodes), both M = 0.6330008426771394. Every check of record exits 0 and every mutation exits 1, as declared.
B13 = 3.3e-16 against the bar 1e-13 (acceptance B13 met). Planted truth: the MMS run (nodes 5.2e-17, Hermite midpoints
7.1e-15) passes, each of its six mutations fails. Two points from the table, not changes to any bar: the psi shift of
1e-12 is seen by B13r (2.0e-12) and not by B13 (1.2e-14), since F2 = e^(2 psi) is at most 6e-3; and `b13_shiftF2`'s B13r
of 1.0 is a 1e-12 absolute shift of an F2 that is below 1e-12 near r = 60.

| id | log | value of record | bar | exit | mutations: value, exit |
|---|---|---|---|---|---|
| B13 | `b13` | 3.331e-16 | <= 1e-13 | 0 | `b13_shiftA`: 1.000e-12, exit 1; `b13_shiftB`: 1.000e-12, exit 1; `b13_shiftu`: 1.000e-12, exit 1; `b13_shiftF2`: 1.000e-12, exit 1 |
| B13r | `b13` | 2.864e-14 | <= 1e-12 | 0 | `b13_shiftpsi`: 2.032e-12, exit 1; `b13_shiftF2`: 1.000e+00, exit 1 |
| E1 | `e_R120` | 6.234e-14 | <= 1e-12 | 0 | `e_R120_q`: 2.548e+00, exit 1 |
| E1 | `e_R150` | 6.012e-14 | <= 1e-12 | 0 |  |
| E2 | `e_R120` | 1.495e-16 | <= 1e-14 | 0 | `e_R120_thin`: 7.301e-13, exit 1 |
| E2 | `e_R150` | 1.495e-16 | <= 1e-14 | 0 |  |
| E3 | `e_R120` | 8.349e-14 | <= 1e-10 | 0 | `e_R120_w`: 6.287e-08, exit 1 |
| E3 | `e_R150` | 8.393e-14 | <= 1e-10 | 0 |  |
| E4 | `e_R120` | 1.110e-16 | <= 1e-13 | 0 | `e_R120_rho`: 2.722e-01, exit 1 |
| E4 | `e_R150` | 1.110e-16 | <= 1e-13 | 0 |  |
| E5 | `e_R120` | 4.636e-12 | <= 1e-10 | 0 | `e_R120_w5`: 9.379e-10, exit 1 |
| MMS | `mms` | nodes 5.184e-17, Hermite midpoints 7.105e-15 | <= 1e-14 | 0 | `mms_coarse`: 8.298e-13, exit 1; `mms_nosrc`: 1.070e+00, exit 1; `mms_hscale`: 1.237e-07, exit 1; `mms_bcl`: 1.259e-09, exit 1; `mms_qrel`: 5.000e-13, exit 1; `mms_double`: 1.205e-13, exit 1 |
| R1 | `rhs` | 1.129e-29 | <= 1e-24 | 0 | `rhs_q`: 7.643e+02, exit 1; `rhs_w`: 2.201e-01, exit 1 |

- `info_old130` (exit 0): B13: max |Delta| over (A, B, u, F2) = 7.773e-12 ; M: 0.6330008426771394 vs 0.6330008426773865, Delta = -2.471e-13; R 120.0 vs 130.0
- `info_old150` (exit 0): B13: max |Delta| over (A, B, u, F2) = 8.622e-12 ; M: 0.6330008426771394 vs 0.6330008426774066, Delta = -2.672e-13; R 120.0 vs 150.0
- `info_old150_new150` (exit 0): B13: max |Delta| over (A, B, u, F2) = 8.622e-12 ; M: 0.6330008426771394 vs 0.6330008426774066, Delta = -2.672e-13; R 150.0 vs 150.0

`info_*` lines (no bar, exit 0): the old #532 backgrounds differ from the new ones by 7.8e-12 to 8.6e-12 in A, B, u,
and by 2.5e-13 to 2.7e-13 in M. B13 against them would be 78 to 86 times its bar, so the old backgrounds do not meet 1e-13.

## Part 2. Binary128 replicates of s_3a on the new background

### Declared before any part 2 log of record

Code: `indep_moment532_quad.py` of #532, unchanged (copy at the issue's base commit 215b91f), binary128 `mixed_newton` with
#532's recipe of record: `--case mini --ell 3 --bgext none --nref 4 --newton 0.1335j --ref -1.062289865e-07,0.133217383804
--bar 1e-6`, N = 9 L + 1 as the base grid, a cell converged when the last Newton step is below 1e-15 within 60
iterations. A cell exits 1 when it did not converge or its zero is more than 1e-6 from #6's s_3a: that exit is a result
(gate G-a below), not a failed run. A cell not finished after 2 h is given up and recorded. New here: `--bgfile`
`data/bg541_R120.npz` (A) or `data/bg541_R150.npz` (B), and `indep_bg541_s.py` (S(L) and the gate readings, copy in
`scripts/`). `scripts/run_part2.sh` is the list of runs; tags `p2_...`.

Cells (L, N, background; "outer radius" = A or B, N changed by about 10 %):

| set | L = 70 | L = 80 |
|---|---|---|
| primary (enter S(L)) | A 631, B 631, A 691 | A 721, B 721, A 661, A 801 |
| extension (reported as S_ext(L), not S(L)) | A 571, B 571, B 691 | B 661, B 801 |

The primary design is #532's (its P1 and P2 cells, with the old R130 -> A and R150 -> B), so S(70) and S(80) compare with
#532's 5.1e-7 and 4.13e-6. The extension cells make the design a full {A, B} x {N} product.

Reported, in this order:

- S(L) = the largest pairwise distance among the converged primary zeros at L, S_ext(L) the same with the extension cells
  added. These are spreads over replicates (outer radius of the background, N); they are not an enclosure and carry none
  of the box truncation offset (a shift common to every replicate at L).
- **S80 passes if S(80) < 1e-6** (the coordinator's bar). S(70) is read against the same bar for information.
- Gate readings, unchanged for the cells: G-a is |z - s_3a(#6)| <= 1e-6 per cell (the coordinator's literal gate). G-b is
  |z - REF| <= spread_REF + S(L) per cell, REF and spread_REF being part 3's values, fixed in part 3's section before any
  part 2 zero is compared with them. The box truncation offset is not removed from either reading.
- For each (L, N) that #532 also ran: the new zero minus #532's old-background zero (A against its R130, B against its
  R150), in Re s and Im s.

Checks, each able to fail, with the expected exit (1 = the check fires):

| id | run (tags `p2_...`) | bar (pass) | mutation or planted fault, and what it must do |
|---|---|---|---|
| Q1b | `q1_L70_N631`: `--check` at s = 0.1332j on A: the double M against the rounded binary128 M, the structured apply against the dense binary128 matrix, a binary128 probe by finite differences | <= 1e-12, <= 1e-30, <= 1e-15 (#532's Q1 bars; on its R130: 3.8e-16, 4.7e-37, 8.3e-17) | `q1_mut_qd`, `q1_mut_qpw`, `q1_mut_qhalf`: matrix mismatch FAIL, on #532's R130 1.7e-4, 1.6e-4, 4.2e-7 (exit 1) |
| S1 | `s_old70`: `indep_bg541_s.py` on #532's three L = 70 logs (old backgrounds), bar 70:1e-6; `s_old80`: its four L = 80 logs, bar 80:1e-6 | S(70) = 5.099e-7 (#532 reported 5.1e-7), exit 0; S(80) = 4.129e-6 (#532: 4.13e-6), exit 1: the bar fires on the old backgrounds, which differ from A and B by about 8e-12 | `s_old70_shift`: one zero moved by 2e-6 in Re s: S(70) 2.16e-6, exit 1 (dev) |

The S1 `s_old80` line is the planted fault for S80: the same recipe on backgrounds with a 1e-11 error must not pass
S80. It ran in development before this text was written and gave the numbers above.

What development runs showed before this text (logs `dev/dev_A_L80_N721.log`, `dev/dev_shift_u_L80_N721.log`,
`dev/dev_shift_psi_L80_N721.log`, same recipe, A at (80, 721)): s = -8.6881126e-08 + 0.13321743865i, 5.82e-8 from #6's
s_3a. Adding the constant 1e-11 to the stored u (or psi) of A moves that zero by 4.5e-12 (or 9e-14): a smooth 1e-11
shift of one stored component is not seen by the zero at the level of S80's bar, so it is not used as a planted fault.
The old backgrounds' effect on the zero (the four old L = 80 zeros spread over 4.1e-6; the old R130 zero of this very
cell is 1.9e-6 from the new one) is therefore not a smooth shift of that size, and the planted fault S1 uses is the old
backgrounds themselves.

### Part 2 addendum: box-length cells (declared before they ran; the primary and extension logs were already read)

`p2_xl_A_3a_L60_N541` and `p2_xl_A_3a_L90_N811`: the same recipe on A at the two neighbouring box lengths (N = 9 L + 1).
Reported as readings only: the zero, its offset from #6's s_3a (G-a at 1e-6, G-c below), its difference from the L = 70
and L = 80 zeros. They enter neither S(70) nor S(80). G-c is #532's declared truncation-aware reading P1t, |z - ref| <=
S(L) + 5.91e-6 x 8^(-(L - 60)/10), kept as a reading only and never in an exit code; it was added to `indep_bg541_s.py`
after the primary logs were read, and changes neither G-a nor G-b. `scripts/run_part2c.sh` runs them, and then the
readings of record (`p2_s_*` below with the final script, `p2_s2_*`).

## Part 3. #6's own solver on the faithful background

### Declared before any part 3 log of record

What is run. `indep_bg541_ref6.py` (committed with this README's stage) drives `polar_solver.PolarProblem` and repeats
`polish_zero.py`'s complex secant (two starting points s0 and s0 + 1e-4, at most 40 steps, a zero converged when the last
step is below 1e-10, `--tol 1e-12`) with a chosen star, because `polish_zero.py` builds its own star and cannot take
another. Both are used unchanged. `PolarProblem` needs `star.w .eps .r0 .R .bg(r) -> (alpha, a, phi, u)`: `FileStar`
supplies that from an `OwnBG` file (alpha = exp(nu/2), a = 1/sqrt(1 - 2m/r), phi = exp(psi), u), so #6's code takes the
part-1 background unchanged. #6's own star (`mini_bs.star_from_shoot(0.08, R)` then three `background.solve_star` passes
at omega = 0.853087) is taken to R = 120 too (`--s6 120`; `polish_zero.py` uses R = 50).

What the solver's truncation parameter is. #6's solver has no box length. It integrates the interior from r0 to the
matching radius rm with `bg(r)`, and uses the vacuum exterior beyond rm (decaying Zerilli, free scalar), rm defaulting
to the first r where phi < 1e-9 (35.11 for every star here). The ladder is therefore over rm (the analogue of L), over
the background, and over the integrator tolerance rtol; R only needs to be at least rm.

Ladder, per zero (3a from 0.1335j, 3b from 0.1385j): backgrounds #6's star R = 50 (rungs default, 40, 48), #6's star
R = 120, `bg541_R120`, `bg541_R150` (rungs default, 40, 50, 60), each at rtol 1e-8 and 1e-10 (the two values
`polish_zero.py` reports). A cell is one (background, rung, rtol); a cell that does not converge is listed, left out of
the spread, and reported. Probe, never in the spread: `probe_rm80_A_3a` (A, rm = 80, rtol 1e-8); the dev run did not
converge (|D| 9e-5 after 40 steps), so exit 1 is the expected result.

REF and its spread (per zero, by `indep_bg541_ref6_spread.py`): REF = the converged cell of `bg541_R120` at the default rm
and rtol 1e-10. spread_REF = the largest |z - REF| over all converged ladder cells; the ranges of Re s and Im s over the
cells are printed beside it. This is a spread over fit choices (background, matching radius, integrator tolerance) of one
method. It is not a rigorous enclosure, and it holds no estimate of #6's method error (the vacuum exterior beyond rm,
the Zerilli integration), which only an independent method can test: part 2's collocation is that method.

The restated planted gate, applied to part 2's zeros (`indep_bg541_s.py --ref REF --spread spread_REF`): G-a, the
coordinator's literal gate |z - s_3a(#6)| <= 1e-6, reported unchanged; G-b, |z - REF| <= spread_REF + S(L), in which the
spread of REF and the replicate spread S(L) are the two error bars and the box truncation offset is not removed.

Checks, each able to fail (tags `p3_...`, expected exit in brackets):

| id | run | bar (pass) | mutation, expected effect (dev) |
|---|---|---|---|
| C1 | `c_s6_3a`, `c_s6_3b`: the driver on #6's own star R = 50 at the default rm, rtol 1e-8 and 1e-10, distance to #6's s_3a = -1.062289865e-07 + 0.133217383804i and s_3b = -8.968263267e-08 + 0.138146034155i [0] | <= 1e-11 (dev, 3a: 4.1e-13) | `c_mut_ref`: the reference moved by 1e-10 in Im s [1] |
| C2 | `c_write6` writes #6's star as a file, `c_s6file_3a` reads it back through the wrapper [0] | <= 1e-11 of #6's s_3a (dev: the same digits as `--s6 50`) | `c_mut_wal` lapse exp(nu) for exp(nu/2): 9.1e-4; `c_mut_wu` u -> -u: 6.5e-6; `c_mut_wm` m x (1 + 1e-6): 2.3e-10 [1 each] |
| C3 | `spread_3a_planted`: each planted fault's zero (`c_mut_wal`, `_wu`, `_wm`) lies farther than spread_REF from REF [0] | seen | `spread_3a_planted_wide`: spread_REF x 1e3 (dev ladder spread about 4e-12, so 4e-9 exceeds `wm`'s 2.3e-10) [1] |

What was seen in development before this text (`dev/dev6_driver.log`, `dev/dev6c_driver.log`, `dev/dev6d_ladder.log`, 12
printed digits): #6's own star R = 50 at the default rm: 4.1e-13 from #6's s_3a; the same star through the wrapper:
identical; `bg541_R120`: 3a 2.5e-13, 3b 2.3e-14 from #6's values; rungs 40, 50, 60 of `bg541_R120`, rungs 40, 48 of the
R = 50 star and rungs default, 60 of the R = 120 star: 1.3e-12 to 4.3e-12 from #6's s_3a, all converged. The ladder's
largest distance is thus expected near 4e-12. The 3b ladder was not run in development.

## Part 2 results of record

Produced by `scripts/run_part2e.sh` (logs `p2_r_*`, final `indep_bg541_s.py`) from the primary cells `p2_c_*`, the extension
cells `p2_x_*` and the box-length cells `p2_xl_*`. Every Newton log exits 0 except the two box-length cells, whose exit 1 is
the script's own offset bar (L = 60: 5.9e-6 from #6's s_3a; L = 90: not converged). Status of every number below:
numerical evidence; S(L) is a spread over replicates (outer radius A or B, N), not an enclosure.

| L | primary cells | S(L) | S_ext(L) (6 cells) | range Re s | range Im s | offset from #6's s_3a | G-a (1e-6) | G-b (spread_REF + S) |
|---|---|---|---|---|---|---|---|---|
| 70 | A 631, B 631, A 691 | 9.599e-10 | 1.201e-9 | 1.8e-10 | 9.4e-10 | 6.083e-7 to 6.095e-7 | 6 of 6 ok | **6 of 6 FAIL** (bar 9.6e-10 + 4.6e-12) |
| 80 | A 721, B 721, A 661, A 801 | **1.508e-7** | 1.508e-7 | 1.5e-7 | 5.7e-9 | 5.4e-8 to 1.164e-7 | 6 of 6 ok | 6 of 6 ok (bar 1.508e-7 + 4.6e-12) |

- **S80 passes**: S(80) = 1.508e-7 < 1e-6 (`p2_r_prim_Ga`, exit 0). S(70) = 9.6e-10 < 1e-6 (`p2_r_prim_S70`, exit 0). #532's
  values on its old backgrounds were 5.1e-7 and 4.13e-6; the S1 control `p2_s2_old80` reproduces 4.129e-6 and exits 1.
- Substitution test (same recipe, same (L, N), only the background changed, `p2_r_prim_Gb` last column): at L = 80 the new
  zero minus #532's old-background zero is +1.9e-6 to +5.8e-6 in Re s and +7e-8 to +2.4e-7 in Im s, so the old backgrounds
  (7.8e-12 to 8.6e-12 from the new ones in A, B, u, F2) account for #532's L = 80 offsets of 1.8e-6 to 5.9e-6. A smooth
  1e-11 shift of u or psi does not move the zero that much (see the development note in part 2's declaration), so what in
  the old backgrounds does it is not isolated here.
- **G-b fails at L = 70 for all six cells, and it is not loosened.** The cells agree to 1e-9 (S = 9.6e-10) and all lie 6.09e-7
  from REF: a common offset, which S(L) and spread_REF cannot see. It is the box truncation seen by #532 (its L = 60 cell
  P0, offset 5.91e-6). Evidence for the attribution: the same cell on the new background gives 5.913e-6 at L = 60
  (`p2_r_box`); the offset is the same for every N and for both outer radii; it falls with L (Im s offsets 6.1e-7 at
  L = 70, 5.2e-8 to 5.8e-8 at L = 80, ratio 11 where P1t has 8). G-c, #532's P1t, S(L) + 5.91e-6 x 8^(-(L-60)/10), is a
  reading only: it holds for all 12 cells (bars 7.40e-7 and 2.43e-7). It is an upper envelope with one number A set at L = 60,
  so it does not isolate the truncation from another common offset. L = 90 (N = 811) did not converge in 60 steps (|ds|
  1.2e-8, residual 2.5e-10, the last iterate 5.2e-7 from s_3a); it gives no zero.
- **The Re s scatter at L = 80 is the size of Re s.** The six zeros have Re s from -5.2e-9 to -1.56e-7 (REF: -1.06e-7), and
  S(80) is that range; Im s agrees to 5.7e-9. A and B at the same N differ in Re s by 9.8e-8 (N = 661), 6.9e-8 (721) and
  2.7e-8 (801), although the two backgrounds agree to 3.3e-16 (B13). At L = 70 the six Re s span 2.3e-10. The cause of the
  jump with L is not found here. The pass of S80 is a statement about |s|, and the sign and size of Re s at L = 80 are not
  reproduced by these cells.

Raw cells: the zeros are in `logs/p2_r_ext_Gb.log` (all twelve, with G-a, G-b, G-c), the box-length cells in
`logs/p2_r_box.log`.

## Part 3 results of record

Produced by `scripts/run_part3.sh` (ladders `p3_l_*`, probe, `p3_spread_*`, controls `p3_c_*`) and `scripts/run_part3b.sh`
(post hoc, `p3_spread_*_hop`). `indep_bg541_ref6.py` repeats `polish_zero.py`'s secant on a chosen star; `polar_solver.py` is
unchanged. The ladder is over the star (#6's own R = 50 and R = 120, the part-1 R120 and R150), the matching radius rm and
rtol (1e-8, 1e-10): 30 cells per zero.

| zero | REF (`bg541_R120`, default rm 35.1085, rtol 1e-10) | distance to #6's value | converged cells | spread_REF (declared) | post hoc |
|---|---|---|---|---|---|
| s_3a | -1.062289866282198e-07 + 0.133217383804247 i | 2.5e-13 | 30 of 30 | **4.594e-12** (range Re s 1.78e-12, Im s 8.10e-12) | the same (30 of 30 stay) |
| s_3b | -8.968263233567586e-08 + 0.138146034155023 i | 2.3e-14 | 24 of 30 | 2.710e-3 (see below) | **2.925e-12** over 22 of 24 (Re s 1.39e-12, Im s 4.04e-12) |

REF is the reading of record for each zero, and spread_REF its spread over fit choices (star, matching radius, integrator
tolerance) of one method. It holds no estimate of #6's method error (vacuum exterior beyond rm, Riccati, DOP853); part 2's
collocation is the independent test of that. What part 2 and part 3 share is the physics statement (mini star, omega =
0.853087, Q = 8 pi, l = 3) and, in the A and B cells, the part-1 background file. The cells on #6's own stars use #6's star
builder and solver only; for 3a they lie within 4.6e-12 of the cells on the part-1 backgrounds.

- **Controls**: C1 passes (3a 4.145e-13, 3b 1.862e-13 from #6's values; `c_mut_ref`, the reference moved by 1e-10: 9.995e-11, exit 1).
  C2 passes (the wrapper reproduces #6's star to the last printed digit; `c_mut_wal` 9.108e-4, `c_mut_wu` 6.541e-6, `c_mut_wm`
  2.329e-10, each exit 1). C3: `spread_3a_planted` sees all three faults beyond spread_REF (exit 0); `spread_3a_planted_wide`, the
  spread x 1e3 = 4.594e-9, does not see `wm` (2.3e-10) and exits 1, as declared.
- **Declared 3b spread is not an error bar of the zero.** Two converged cells (#6's R = 50 star, rm = 48, both rtols) landed
  on a neighbouring zero at Im s = 0.140856, 2.71e-3 away, and the declared rule takes the largest distance. Six more cells
  (rm = 50 on the R = 120 star, `bg541_R120`, `bg541_R150`, both rtols) did not converge in 40 steps and are listed in
  `p3_spread_3b` and left out. The post hoc reading (`--hop 1e-6`, added after the ladder logs were read, never in an exit
  code of a declared job) drops the two hopped cells: 22 cells, spread 2.925e-12.
- **The missing cells are the starting pair, not the zero.** From the converged zero as the start (development runs in
  `dev/`, one rtol): #6's R = 50 star at rm = 48, 3b: converged in 2 steps, 3.56e-12 from REF (`dev8`); #6's R = 120 star at
  rm = 50, 3b: 2.18e-12 from REF (`dev7`); `bg541_R120` at rm = 80, 3a, the probe that did not converge: 2.99e-12 from REF
  (`dev9`). The 3a value is inside the 3a spread (4.6e-12); the 3b values are of the size of the 3b post hoc spread
  (2.9e-12), 3.56e-12 a little above it. Why the secant from 0.1335j and 0.1385j leaves the zero at rm = 48, 50 and 80 but
  not at 40 and 60 was not tested.
- **Probe** `p3_probe_rm80_A_3a`: not converged (|D| 9.1e-5 after 40 steps), exit 1, as declared; never in the spread.

### The restated gate

G-a, the coordinator's literal gate against #6's s_3a: 12 of 12 part-2 cells ok (offsets 5.4e-8 to 6.1e-7). G-b, the zero
against REF within spread_REF(3a) + S(L): L = 80 passes 6 of 6 and L = 70 fails 6 of 6 (above). spread_REF is 3e-5 of S(80), so the
gate at L = 80 is the replicate spread; #6's reference adds nothing to it at that level. The gate does not see the common
offset of L = 70, which is why G-c is kept as a reading and not as a gate.

## Disclosures and discrepancies

- The first version of `indep_bg541_s.py` read the tag from the QNEWTON line and found no zero in logs written without
  `--tag`. It was rewritten (tag from the log's file name); its S1 runs `p2_s_old*` are kept and the final script's are
  `p2_s2_*`.
- G-c and `--hop` were added to scripts after the logs they read had been read; both are readings and neither is in the exit
  code of a declared job. The declared `p3_spread_*` logs ran under 8283fbb, the hop jobs under cb50e9e.
- The part 3 declaration says the 3b ladder was not run in development; it is where the hop appeared.
- The old #532 R130 and R150 backgrounds do not meet 1e-13 (7.8e-12 to 8.6e-12 from the new ones); the new R120 and R150
  agree to 3.3e-16.
- The Re s scatter at L = 80 and the L = 90 non-convergence are open (above).
- The graph `graph/indep_bg541_offset.svg` (offset of each converged cell from #6's s_3a against L, old and new backgrounds)
  was drawn by `indep_bg541_graph.py` at e4bbae3 and checked rendered in a browser (headless Chrome) in light and dark mode.
