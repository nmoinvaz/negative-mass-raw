# I501-rpi5: independent l = 2 polar solver for the compact phantom star: checks, bars, mutations, independence record, planted runs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 3 processes of mine, nice 10).
Issue: https://github.com/nmoinvaz/negative-mass/issues/501 (confirm #366's growing zero s = 9.92681e-5 + 0.0190681i at
alpha_0 = 1.30, l = 2, with a code that does not use #6's solver).
Code: `phase2/nonradial/indep_polar501*.py` on branch `wip/i501-indep-polar`. Everything below is **numerical evidence**
unless marked *checked symbolically* (a sympy identity, exact).

Layout: `scripts/` (development drivers and launchers), `logs/` (every log, none overwritten; `derive/`, `reduce/`,
`compare/`, `background/`, `planted/`, `solver_mutations/`), `data/` (`indep_eqs_final.pkl` = own separated equations,
`polar_eqs_of_record_run.pkl` = a run of `derive_nonradial.py`, `minibs_own_star.npz` = own mini-BS background).

## Declaration, part 1 (written before any eigenvalue evaluation at the T10 star)

### The code

```
indep_polar501_derive.py   own Palatini linearization in (t, r, x = cos th, phi), scalars p, q  -> separated equations
indep_polar501_reduce.py   RW gauge, algebraic constraint, first-order system y' = T y, scalings -> indep_polar501_coef.py
indep_polar501_bg.py       background from the snapshot (cubic Hermite) or own static-star solver; ODE residual
indep_polar501.py          Chebyshev collocation on the positive half of [-L, L], outer rows, bordered Newton in s
indep_polar501_compare.py  separated equations vs `derive_nonradial.py` (the equations of record) at random states
indep_polar501_bgcheck.py  background vs the own static-star ODEs
```

Outer conditions at r = L: Robin conditions for a, b (decaying Yukawa branch, kappa_p = sqrt(1 - (w + i s)^2),
kappa_q = sqrt(1 - (w - i s)^2)) and the outgoing Zerilli condition from an inward Riccati integration started at r_far
from the asymptotic series, through the Moncrief map. The exterior is vacuum Schwarzschild of mass M = m(R).

### Independence record

Read before or while the code was written (allowed by the task):
- `phase2/nonradial/RESULTS.md` lines 1-230 at the start, later 52-70 and 486-494 (the printed Moncrief map; the mini-BS
  mode of #6: s = -5.35350e-5 + 0.11951908i, paper 0.1195 - 5e-5 i);
- `phase2/nonradial/derive_nonradial.py` **in full (252 lines) at 21:26 UTC, before `indep_polar501_derive.py` was
  written (21:32)**. The own derivation is therefore not blind to its structure. What is own: coordinates x = cos(theta),
  the Palatini identity, A and B as plain functions, the scalar pair p, q instead of F, G, the reduction and scalings;
- `phase2/nonradial/background.py` in full at 21:26 UTC and lines 1-136 again at 22:11 (the static-star equations;
  `own_star` follows its variables and boundary conditions, so the background solver shares its formulation);
- `phase2/boson_star.py` constants and the header (LAM = 10240, MU = LAM^2/4.8, eps = -1 phantom);
- the snapshot `I6-mac/stars/snap/star_a1.3000.npz`;
- titles of issues from `gh search issues` (first minutes); my auto-memory notes from #502-#520, which describe #6's
  determinant D(s), winding counts and the restart machinery. They count as shared knowledge; none of that machinery is
  used here.

Not opened: `polar_solver.py`, `compact_polar*.py`, `winding2*.py`, `taylor_*`, scripts and closing summaries of #366-#520.
**One slip:** a grep of `phase2/nonradial/mini_bs.py` printed two lines, `bs.LAM = 0.0; bs.MU = 0.0` and
`PolarProblem(st, 2, LAM=0.0, MU=0.0, phi_cut=1e-9)`. I learned that #6's mini-BS check uses a cut at phi = 1e-9 with
a vacuum exterior. Nothing else of that file was seen. The cut turned out not to matter here (see planted results).

What the two codes share:

| shared | effect if wrong |
|---|---|
| model: action, V(z) = z/2 - Lam z^2/4 + mu z^3/6, Q = 8 pi eps, G = c = m = 1 | both wrong the same way |
| the T10 background (snapshot from #6's follow) and its omega, M, R | background errors common; only the ODE check below sees them |
| Regge-Wheeler gauge with H2 = H0 (derived here as c1, but the gauge is the same) | none found: gauge-invariant s |
| outgoing Zerilli condition at a finite radius in a vacuum exterior (concept; the printed Moncrief map of RESULTS.md) | map checked in vacuum (c6) only |
| the reference numbers (T10 s, mini-BS mode) and the issue's box | the comparison targets |
| knowledge of D(s), winding counts (memory notes) | not used |

Not shared: the equations' derivation path, the unknowns (a, b scalars, scaled variables), the discretization
(collocation eigenproblem, no determinant, no winding count, no shooting), the Newton variable, the outer scalar
condition, the Riccati/series exterior code.

### What was seen at the real T10 star before this declaration

No eigenvalue computation at T10. Four development probes (21:26-21:50 UTC; `scripts/explore8.py` and inline shell
python of the session):
1. array shapes and edge values of the snapshot (4492 nodes, R = 72.43074, p = omega = 0.4328271212979357, alpha_c = 1.3);
2. M = m(R) = -6.501539990528183, phi_c = 0.018806, phi(r) at r = 10, 20, 30, 40, 50, 60, 72 = 0.018816, 0.018848,
   0.018192, 1.74e-5, 4.12e-9, 8.8e-13, 3.1e-17; and the **nodal** residual of the own static-star ODEs using the stored
   `yp` (relative 0 for psi, 2.2e-10 for u, 2.1e-15 for m, 5.1e-15 for nu);
3. a profile table of the T10 background at r = 1, 3, 5, 8, 10, 12, 15, 18, 20, 22, 25, 28, 30 (phi, m, 2m/r, alpha,
   rho, p_r; e.g. m(10) = -0.158, m(28) = -3.61, alpha 1.2882 at 10 and 1.2115 at 28, rho about 4e-5);
4. the coefficient lambda(r) of dC/dr = lambda C (constraint propagation) at 10 radii of the T10 star: lambda r = -2.0 near
   the center, -1.95 at 10, -1.80 at 20, -1.60 at 28, -2.02 at 35.

At 22:23 UTC `scripts/own_t10.py` also tried an own static-star re-solve of the T10 parameters (a background
computation, no perturbation). It raised "no central amplitude found" (`logs/background/own_t10.log`).

Consequence: the bar of B1 below (midpoint residual, 1e-5) was set after probe 2 and is not blind.

## Checks, bars and mutations

Every mutation breaks one ingredient and must make its check fail (exit 1 for a script; "fires" for a solver run).
"Fires" for a solver run: |s_mut - s_base| >= 1e-7 (50 times the N-spread of 2e-9 seen at L = 50, N = 351 vs 441) or
constraint residual >= 1e-6. This criterion was chosen after the development effects below were seen; it is not
blind. It is used again unchanged on any later solver mutation, and no T10 datum entered it. A mutation that moves s
by less is reported as not firing, not rescued by a smaller criterion, at identical settings. Dev-run = run on the planted mini BS or on the symbolic equations.

| id | check | bar | `--mutate=` | dev-run effect (mutated) | unmutated |
|---|---|---|---|---|---|
| D1 | background residuals of the own derivation vanish on the background equations (`indep_polar501_derive.py`) | all 5 residuals exactly 0 | `bgq` (Q -> -Q in A', B') | exit 1, residuals nonzero | PASS, exit 0 (`logs/derive/derive_final.log`) |
| R1 | c1 traceless part = (H0 - H2)/2 (`indep_polar501_reduce.py`) | exact | `pp` ((phi phi) eq. x 1.1) | c1 FAIL | PASS |
| R2 | c2 constraint rows have rank 1 | sv2/sv1 <= 1e-12 | `ttrow` | c2 FAIL | PASS |
| R3 | c3 dC/dr = lambda C | spread <= 1e-12 | `cdrift` | c3 passes, c6 FAIL (caught by c6) | PASS |
| R4 | c4 no leftover f' | none | `nofs` | c4 FAIL | PASS |
| R5 | c5 scaled = unscaled system | rel <= 1e-8 | `uscale` | c5 FAIL | PASS |
| R6 | c6 vacuum Zerilli identity under the Moncrief map (*checked symbolically*) | residual exactly 0 | `moncrief` (3 -> 2) | c6 FAIL | PASS |
| E1 | own equations = `derive_nonradial.py`'s at 7 random states, 8 pairs (tt, tr, rr, tx/tth, rx/rth, KGR, KGI, trace/ang_tr) | rel diff <= 1e-10, scale c in {+-1, +-1/2, +-2} | `qsign`, `gsign` | `qsign`: 8 of 8 pairs FAIL (rel diff 0.33-1.0); `gsign`: 5 of 8 FAIL (0.43-1.0), the pairs rr, rx, trace are unchanged by the sign of G and pass; exit 1 for both | PASS, rel diff <= 1.5e-15, c = 1 (0.5 for trace) |
| B1 | background spline satisfies own static-star ODEs at node midpoints (`indep_polar501_bgcheck.py`) | max component <= 1e-5 | `bgq`, `bglam` | mini: bgq 0.35 / 2.0 / 0.58 FAIL; bglam **cannot fire on the mini BS** (Lam = 0) | mini 1.7e-12 PASS |
| P1 | planted mini-BS mode (omega = 0.853087, M = 0.633001) vs reference | abs diff <= 1e-6 in Re s and Im s at converged L, N | see S-rows | L = 40: dIm 1.44e-6 **missed**; L >= 50: <= 4e-8 (below) | below |
| S1 | solver `qsign` (L = 50, N = 351) | fires | `qsign` | s = 1.161e-5 + 0.119428i; dIm -9.1e-5; cres 7.9e-3 | s = -5.35369e-5 + 0.1195191194i, cres 7.3e-10 |
| S2 | solver `moncrief` | fires | `moncrief` | dRe -2.4e-7, dIm +2.3e-7 (L = 50); dRe +4.9e-7, dIm +2.6e-7 (L = 30) | |
| S3 | solver `kappa` | fires | `kappa` | dIm +2.1e-6 (L = 50); +7.6e-4 (L = 30) | |
| S4 | solver `omega` (x 1.01) | fires | `omega` | dIm -1.07e-3, cres 1.3e-3 | |
| S5 | solver `lead` (Riccati start from the leading term) | fires **at rfar = 100** | `lead` | rfar 2000: dRe 2e-9, dIm 2e-9 (does not fire); rfar 300: dRe +1.0e-7; rfar 100: dRe -1.1e-6 | |
| S6 | solver `ell` | fires | `ell` | dIm +1.4e-2, cres 3.6e-5 | |

Notes on the table: R3's mutation `cdrift` does not make c3 fail (c3 passes under it); only c6 catches it, so c3 has
no mutation that fires it. This is a gap in the check, reported as it is. S2 is weak on the mini BS because the exterior only sets the radiative damping (Re s is 5e-5 there);
the symbolic check R6 carries that ingredient, and L-independence at T10 (A4) tests it again at M/L = 0.1.
`bglam` is a no-op on any Lam = 0 background. A planted star with Lam != 0 was not obtained: `own_star` found no central
amplitude for the T10 parameters (`logs/background/own_t10.log`; the shooting classification is written for eps = +1) and the
eps = +1 sextic star at omega = 0.99 failed the BVP mesh limit. So `bglam` is first exercised at T10 as a control: it
must give a residual >= 1e-3 there, else B1 cannot see the Lam term.

### Planted mode, protocol and result

Planted case: Mini BS I (Lam = mu = 0, eps = +1, omega = 0.853087, M = 0.6330008, own background `data/minibs_own_star.npz`).
Reference: s = -5.35350e-5 + 0.11951908i (#6; paper 0.1195 - 5e-5 i). Convention e^{st}, Im s > 0.
The bar 1e-6 was planned before the first run but not written to a file until here.

First converged value (L = 40, N = 341): Im s = 0.119520523, 1.44e-6 above the reference: **the planned bar was missed.**
A first hypothesis (the reference is cut at phi = 1e-9, r = 35.3) is not needed. The L-scan with N proportional to L
(`logs/planted/planted_summary.txt`) shows the truncation error of the vacuum exterior and Robin conditions at r = L:
dIm = 9.15e-4, 2.17e-4, 4.5e-5, 1.4e-6, 3.9e-8 at L = 20, 25, 30, 40, 50 (decay about e^{-0.35 L}; the mini BS is weakly
bound, kappa_q = 0.23), and 1.1e-8 at L = 56 (N = 491). At L = 50 (N = 441) dRe = 1.7e-10, dIm = 3.9e-8; at L = 56
dRe = 4.0e-9, dIm = 1.1e-8. N needs about 9 L: at L = 56, N = 391 is not converged (cres 5.6e-8, Re s 4e-8 off).
The reference is therefore reproduced to <= 4e-8 once L >= 50. rfar-independence: the unmutated s at L = 50, N = 351
for rfar = 100, 300, 2000 differs by 8.5e-11 (Re) and 4.8e-10 (Im) between 100 and 2000
(`logs/solver_mutations/mutdevlead`, `mutdev`). Drop rows at L = 40, N = 281 (`logs/planted/scan2.log`): (3,5,1) and
(3,5,0) agree to 1e-12; the rows ending in 2 and the first default (4,6,2) are poor at N = 161-221 (Re s off by 1e-6 to
3e-5, constraint residual 1e-7 to 3e-4) and within 3e-10 at N = 281.
Limit of the planted comparison: dIm s / d omega = -1.0 (`logs/planted/sens_w.log`: omega +-5e-7 moves Im s by -+5e-7),
and the reference omega = 0.853087 is a six-digit print. The bar 1e-6 therefore equals about twice the rounding of omega.
The 4e-8 agreement at L >= 50 shows that the printed omega, the model and the exterior reproduce #6's number; it does not
show the code correct at the 1e-8 level. The planted mode does not test Lam, mu or eps = -1 (E1 and B1 carry those).

## Declaration, part 2: protocol for T10 (fixed here, before any eigenvalue run)

Inputs: snapshot `star_a1.3000.npz` unchanged; s_ref = 9.92681e-5 + 0.0190681i; box Re s in [5e-5, 1.5e-4],
Im s in [0.018, 0.020] (the issue's; never moved after a count).
Defaults: drop (3,5,1), rfar 2000, Newton tolerance |ds| < 1e-9 (30 iterations), start s0 = s_ref.

Grid G: L in {50, 60, 70} x N in {9 L, 12 L} rounded up to odd (451, 601, 541, 721, 631, 841): 6 runs.
Extras at (L = 60, N = 541): rfar 1000 and 4000; drop (3,5,0); Newton starts at the four corners and the center of the box.

| id | acceptance | bar |
|---|---|---|
| A0 | B1 on the snapshot, with controls | residual <= 1e-5; `bgq` and `bglam` >= 1e-3 |
| A1 | every G run converges (|ds| < 1e-9) to a root with |s - s_ref| <= 1e-6 | else: report the roots and the differences as a **disagreement** |
| A2 | sign of Re s resolved: all G runs have Re s > 0 and the spread (max - min) of Re s over G <= 0.1 min Re s | else not resolved |
| A3 | spread of Im s over G <= 1e-6 | else not converged |
| A4 | L-independence: part of A2 and A3 (spread over L at fixed N rule); a wrong exterior map shows here | |
| A5 | extras agree with the base run within 1e-7 | else report |
| A6 | constraint residual of every eigenvector <= 1e-6 | else report |
| A7 | five box starts reach the same root | else report |

"Confirmed" requires A0-A3 and A6. A zero found with |s - s_ref| > 1e-6, or with Re s <= 0, or none in the box, is
reported as such with both numbers; the thresholds are not changed. Stop conditions: any failed planted check (D1-R6, E1,
P1 at L >= 50, S1-S6 must fire) stops the work until the cause is known. Any extension (argument-principle count on the box
boundary, own re-solve of the T10 background, alpha_0 = 1.10) gets its bars written here first.

### Addendum written after the pilot and A0, before the grid (the pilot value is therefore known)

A0 (`logs/background/t10_*.log`): the T10 snapshot satisfies the own ODEs to 5e-12 (bar 1e-5); `bgq` gives 2.0 and
`bglam` gives 16.8, so B1 sees both the eps and the Lam terms (control bar 1e-3 met). The `bglam` control of B1 is
therefore met at T10, as the table said it could be only there.

Pilot (`logs/t10/pilot_L50_N451_rfar2000.log`, code 99f79e6, 14 s): s = 9.926837644e-5 + 1.906807286e-2 i,
constraint residual 5.2e-9, two Newton steps from s_ref. The reference prints 9.92681e-5 + 0.0190681 i (six digits). The
Im parts agree within that print (diff 2.7e-8, print resolution 1e-7). The Re parts differ by 2.8e-10, more than the print
resolution (1e-10 / 2). Not interpreted yet; the grid decides. The pilot is not part of grid G.

Precision: the solver runs in float64 only. The issue's "two precisions (or tolerances)" is met by tolerances:
two resolutions (N = 9 L and 12 L), two Newton starts, and the noise test below. No extended-precision run exists.

Controls to run at T10 after the grid, at (L = 60, N = 541, rfar 2000), bars fixed now:
- T1 `qsign`, `omega`, `ell`, `kappa`, `moncrief`: each must move s by >= 1e-7 or give a constraint residual >= 1e-6
  (the dev criterion above), else it is reported as "T10 cannot see this ingredient". `lead` at rfar = 100 (the
  mini-BS dev showed it only fires there).
- T2 noise test: every coefficient matrix entry multiplied by 1 + 1e-10 xi (xi unit normal, 3 seeds). The shift of s per
  1e-10 gives the sensitivity; the float64 roundoff shift is projected by 1e-6 times that. Bar: projected Re s shift
  <= 0.01 Re s (1e-6), else the sign of Re s is not resolved by float64. This needs a `--noise` flag, added in a later
  commit; the planted mini-BS case is rerun with the flag first (unmutated s unchanged at noise 0).
  The flag is a separate file, `indep_polar501_noise.py` (the solver file stays frozen at 99f79e6).
- T2b validity of the linear projection: a solve with every matrix entry rounded to float32 (relative rounding rms
  3.4e-8) must move s by 0.1 to 10 times the projected rms shift (the shift at eps = 1e-10 times 3.4e-8 / 1e-10). Outside
  that range the projection is not trusted and A2 stays unresolved by float64. This is the part of T2 that can fail.
- T3 `bgq` / `bglam` of B1 at T10: done (A0).

### Addendum 2, written after the grid, T1 and the planted-mini noise runs, before the T10 noise run

Known when this was written: the grid G and the extras meet A1-A3, A5-A7 (`logs/t10/eval_t10_grid_v2.log`; the first
`eval_t10_grid.log` did not check the Newton step |ds| < 1e-9, the v2 script does, same output). T1 at (L = 60, N = 541)
(`logs/t10/eval_t10_t1.log`): `qsign`, `omega`, `moncrief`, `lead` (rfar 100) fire, `ell` fires with no converged root
(constraint residual 1.55e-6), `kappa` is **not seen** (shift 1e-14): the scalar tail of the T10 star is below 1e-9 at
r = 50 (phi(50) = 4.1e-9), so the Robin condition at L = 60 has nothing to act on. By the bar above this is reported as
"T10 cannot see `kappa` at L = 60".

Planted-mini noise test (`logs/noise/mini_L50_N441.log`, code 82c84fa plus the `epsscale` option, which does not touch the
unmutated path): projected float64 shift Re 5.5e-11, Im 4.5e-11 (bar 1e-6); float32 rounding moves s by 3.3e-3, the projection
gives 1.8e-2, ratio 0.18 (inside [0.1, 10], near its lower edge; response at 3e-3 is sublinear); PASS. The mutation
`--mutate=epsscale` (noise applied at 1e6 times the stated eps, projection unchanged) gives ratio 0.00, T2b FAIL, exit 1
(`logs/noise/mini_L50_N441_epsscale.log`); T2 itself is not tripped by it (projected Re 6.9e-9), only T2b is.
Seed 0 of that run (L = 50, N = 441) gives Re s = -5.353505141e-5, while the earlier planted run of the same configuration
(`logs/planted/planted_summary.txt`) gave -5.353517336e-5: they differ by 1.2e-10 in Re s. The thread count of the earlier run
is not recorded. Hypothesis, not tested yet: the difference is float64 roundoff (summation order) of the size the noise test
projects (5.5e-11). T2c below tests it.

Further controls, bars fixed now (all reads of the real star beyond the fixed grid; none enters A1-A7):
- T1b `kappa` at (L = 40, N = 361, rfar 2000), against the unmutated run at the same (L, N): the same T1 bar (shift >= 1e-7 or
  constraint residual >= 1e-6), else "T10 cannot see `kappa`" stands. Tags `T1b_base_L40`, `T1b_kappa_L40`.
- T2 at T10, (L = 60, N = 541, rfar 2000, eps 1e-10, seeds 1-3, float32 run), bars as in the T2 and T2b lines above:
  projected Re s shift <= 1e-6 and linearity ratio in [0.1, 10], else the sign of Re s is not resolved by float64.
  Tag `T10_L60_N541` in `logs/noise/`.
- T2c summation-order check: the unmutated solve with 2 BLAS threads (the grid and the noise runs use 1) at the mini
  (L = 50, N = 441) and at T10 (L = 60, N = 541). Bar: |s(2 threads) - s(1 thread)| <= 10 x sqrt(pre^2 + pim^2), pre and pim
  the projected shifts of the T2 run of the same case; else the projection underestimates float64 roundoff and T2 is not
  trusted. The 1-thread references are seed 0 of the noise runs and `G_L60_N541`. Run alone, because 2 threads use the
  2-process budget. Tags `T2c_mini_2thr`, `T2c_t10_2thr`.

### Addendum 3, follow-on at alpha_0 = 1.10: protocol, written before any eigenvalue run at that star

Results of Addendum 2's controls (known now): T2 at T10 projected float64 shift Re 1.7e-15, Im 9.7e-16, linearity ratio 0.24,
PASS; T2c at T10 |ds| = 9e-16 (bar 2e-14) and at the mini |ds| = 1.6e-10 (bar 7e-10), both met; T1b `kappa` at L = 40 shifts s by
(1.5e-5, 7.5e-4), fires. Logs: `logs/noise/T10_L60_N541.log`, `logs/t10/T2c_*.log`, `logs/t10/T1b_*.log`.

Code change: `load_bg('t10')` reads the snapshot path from `I501_SNAP` (default the 1.30 file), commit 37ccfaa. The 1.30 results
above ran at 99f79e6 / 4027dd6. Regression bar: `G_L60_N541` rerun at 37ccfaa must reproduce its s to 1e-12 (tag
`R_L60_N541_37ccfaa`).

Read before this addendum (no eigenvalue evaluation): the profile of the 1.10 snapshot `star_a1.1000.npz` (own `SnapBG`): 1973
nodes, ends at R = 60.0 (the 1.30 file ends at 72.43), omega = 0.431253, M(R) = -0.950398, m(r) constant to 6 digits from r = 30,
phi(20) = 1.9e-4, phi(30) = 2.0e-8, phi(40) = 2.2e-12, phi(60) = 2.8e-20; and the unmutated B1 residual (6.4e-13, 5.1e-14, 2.6e-13,
3.7e-12). Beyond the snapshot there is no background, so L <= 60.

Reference: s_1 = 1.4415e-4 + 0.0528 i at alpha_0 = 1.10, taken from the runner's auto-memory of #505 (rounded: Re 5 digits,
Im 3 digits; shared knowledge, recorded here). The raw data of I505-rpi5 and the compact_polar scripts are not opened. The print
resolutions are 5e-9 (Re) and 5e-5 (Im), so the bars of the 1.30 case (1e-6 on |s - s_ref|) cannot be used for Im.

Grid H (own T10 pattern, N = 9 L and 12 L rounded up to odd, tags `H_L<L>_N<N>`): L in {40, 50, 60}, N in {361, 481, 451, 601, 541, 721}.
Extras at (L = 50, N = 451): rfar 1000 and 4000, drop (3,5,0), five Newton starts. The box for the starts is
Re s in [0.9e-4, 1.9e-4], Im s in [0.0508, 0.0548] (the reference +- 5e-5 and +- 2e-3), centered at the reference; fixed here.

| id | acceptance | bar |
|---|---|---|
| F0 | B1 on the 1.10 snapshot with controls | residual <= 1e-5; `bgq` and `bglam` >= 1e-3 |
| F1 | every H run converges (last |ds| < 1e-9) to a root with abs(Re s - 1.4415e-4) <= 1e-7 and abs(Im s - 0.0528) <= 1e-4 | else report the roots as a **disagreement** |
| F2 | all H runs have Re s > 0 and the spread of Re s over H <= 0.1 min Re s | else not resolved |
| F3 | spread of Im s over H <= 1e-6 | else not converged |
| F5 | the three extras agree with H at (L = 50, N = 451) within 1e-7 | else report |
| F6 | constraint residual of every eigenvector <= 1e-6 | else report |
| F7 | five box starts reach the same root, within 1e-7 of H at (50, 451) | else report |

"Confirmed at 1.10" requires F0 to F3 and F6. Controls at 1.10, same bars as T1 and T2: at (L = 50, N = 451) `qsign`, `omega`,
`ell`, `moncrief` each move s by >= 1e-7 or give a constraint residual >= 1e-6 (tags `U1_<name>`); the noise test (T2, T2b) at
(L = 50, N = 451), tag `H_L50_N451` in `logs/noise/`. `kappa` and `lead` are not repeated at 1.10: the scalar tail is below
1e-8 at r = 30, so only L < 30 could see `kappa` (T1b and the mini BS show it fires where the tail exists). A disagreement
or a missed bar is reported as it stands; the box and bars are not changed after a count.

### Addendum 4, written after the 1.10 grid, extras, starts, U1 controls and noise test; before the noise diagnostic below

Known when this was written (`logs/t10/eval_h110.log`, `logs/noise/H_L50_N451.log`, `logs/t10/R_L60_N541_37ccfaa.log`):
F1, F2, F3, F5, F6, F7 met; the four U1 controls fire; the 1.30 regression at 37ccfaa reproduces `G_L60_N541` to the last
printed digit (bar 1e-12). The **1.10 noise test fails its linearity check T2b**: projected float64 shift Re 3.6e-16, Im 4.8e-16
(bar 1e-6, met), but the float32-rounded run moved s by 1.20e-9 against a projected 1.28e-7, ratio 0.01, outside [0.1, 10]
(the mini gave 0.18, T10 0.24). By the T2b rule above the projection is **not trusted at 1.10** and the sign of Re s at 1.10 is
not resolved by float64 *by this test*. The bar is not changed. F2 (Re s > 0 at all six grid runs, spread 4.2e-9) is a separate
check and is met. "Confirmed at 1.10" required F0 to F3 and F6, so it stands; the failed T2b is reported next to it.

Diagnostic of the cause (no bar above is touched; its own bars are fixed here). Script `scripts/noise_eps_scan.py`, same code
(37ccfaa), (L = 50, N = 451, rfar 2000), seeds 1, 2, 3 (the same xi as the logged runs), tag `H_L50_N451_scan` in `logs/noise/`.
r(eps) = rms over the seeds of |s_noisy - s_clean| / eps. The reference r(1e-10) is parsed from `logs/noise/H_L50_N451.log`
(about 3.8). Hypotheses for ratio 0.01: (a) the response of s to the matrix noise is not linear up to 3.4e-8; (b) float32
rounding is structurally less effective than the multiplicative complex noise of equal rms, because 1 + eps xi perturbs the
smaller of the real and imaginary parts of an entry at the level eps times the entry's modulus, while float32 rounds each
part relative to itself.
- Q1 (linearity in eps), eps in {1e-10, 1e-9, 1e-8, 3.4e-8}: all r(eps) / r_ref within [1/3, 3]. Met means (a) is false.
  Not met means the response is nonlinear and the linear projection is not valid at the float32 level at this star.
- Q2 (multiplicative noise at the float32 level): rms |s_noisy - s_clean| at eps = 3.4e-8 divided by the float32 shift 1.20e-9;
  reported, class "structural" when >= 10, else "not structural".
- Q3 (componentwise noise): real and imaginary parts of every nonzero entry each multiplied by 1 + 3.4e-8 xi (xi real unit
  normal, independent per part, seeds 1, 2, 3). rms shift within [0.1, 10] times the float32 shift: hypothesis (b) supported;
  otherwise (b) is not supported by this test and the cause stays open.
- Mutation `--mutate=epsscale` (noise x 1e6, stated eps unchanged), eps = 1e-10 only: Q1 must fail (r / r_ref >> 3). Dev run first.
Whatever Q1 to Q3 give, the answer is reported as it stands; no threshold of F1-F7, T2 or T2b is changed by it.

### Addendum 4b, written after the scan `logs/noise/H_L50_N451_scan.log` (Q1 to Q3 known), before the mask run

Q1 met: r(eps) = 3.775 at all four eps, r/r_ref = 1.000; the response of s to the matrix noise is linear from 1e-10 up to 3.4e-8
(also at 1e-4: the mutation dev run `H_L50_N451_scan_epsscale_dev.log` gives r/r_ref = 1.0e6, Q1 fails, exit 1, as it must).
Hypothesis (a) is false. Q2: the multiplicative noise at the float32 level moves s by 1.28e-7, 107 times the float32 shift
(1.20e-9): class "structural". Q3: componentwise noise at 3.4e-8 moves s by 1.06e-7, 89 times the float32 shift: hypothesis (b)
is not supported. The cause of the small float32 shift is open. One further hypothesis, with its bar fixed before the run:
(c) the root is sensitive mostly to entries that float32 represents exactly (0, +-1, small integers and dyadic rationals in the
outer rows and boundary conditions), which the float32 rounding leaves unchanged and the noise perturbs.
- Q4: componentwise noise as in Q3 at 3.4e-8, applied only to the real or imaginary parts that the float32 round trip changes
  (mask recomputed at every assembly); seeds 1, 2, 3. rms shift within [0.1, 10] times the float32 shift (1.20e-9): (c) supported;
  otherwise (c) is not supported and the cause stays open. The count of masked and unmasked nonzero parts is printed.
- Mutation `--mutate=allentries` (mask ignored, equal to Q3 in effect): Q4 must fail (expected ratio near 89). Dev run first.
Script `scripts/noise_exact_mask.py`, tags `H_L50_N451_mask_dev` and `H_L50_N451_mask`. This is the last diagnostic; whatever it gives,
the 1.10 noise test stays reported as failed (T2b), and no bar is changed.

## Development runs and logs

| what | log |
|---|---|
| derive (first, final, `bgq`) | `logs/derive/` |
| reduce checks, mutations | `logs/reduce/` (`reduce3.log` unmutated PASS, `reduce_mut_*.log`) |
| equations vs `derive_nonradial.py`; first attempt died on a sympy symbol-assumption mismatch (kept) | `logs/compare/` |
| background residual of the own mini BS and mutations; own T10 re-solve attempt (failed) | `logs/background/` |
| L-scan and drop scan on the mini BS | `logs/planted/` |
| solver mutations | `logs/solver_mutations/mutdev` (L = 50, N = 351), `mutdev30` (L = 30, N = 281), `mutdevlead` (rfar 100, 300) |

Mistakes caught while building (kept in the logs): `A_0` undefined in the generated coefficients (alias line added); a Newton
tolerance of 1e-13 |s| below the noise floor (1e-9 absolute); L-scans with too small N (meaningless; redone with N ~ 7-9 L);
the swap of the mini-BS background for `background.solve_star` failed ("no bracket", `logs/planted/swap_bg.log`, not used).

## Real star results

Everything here is **numerical evidence**. Code: `indep_polar501*.py` on `wip/i501-indep-polar`; 99f79e6 (solver; the T10 grid, extras
and T1 ran here), 4027dd6 (noise test; T2, T2b, T2c ran here), 37ccfaa (snapshot path from `I501_SNAP`; the 1.10 runs and the 1.30
regression ran here). Evaluation scripts: `scripts/eval_t10_grid.py` (v2 used), `eval_t10_t1.py`, `eval_h110.py`, `graph_I501.py`
(`graph_I501.svg`, `graph_I501_table.txt`). Every number below is in a log named in the table.

### alpha_0 = 1.30 (T10 star), l = 2, phantom eps = -1

Answer: the independent code finds a zero at s = 9.926839e-5 + 0.01906807 i (L = 60, N = 541; `G_L60_N541`), 2.7e-8 from the
reference 9.92681e-5 + 0.0190681 i (Re 2.7e-10, Im 2.7e-8 away). Re s > 0 at all six grid runs, Re s in
[9.9268376e-5, 9.9268386e-5], spread 9.8e-12.

| id | acceptance (bar) | result | log |
|---|---|---|---|
| A0 | background ODE residual <= 1e-5; `bgq`, `bglam` >= 1e-3 | MET: 4.9e-12; `bgq` 2.0, `bglam` 16.8 (largest component of each) | `logs/background/t10_*.log` |
| A1 | six grid runs converge (last step < 1e-9), each within 1e-6 of s_ref | MET: 6/6, all within 2.7e-8 | `logs/t10/eval_t10_grid_v2.log` |
| A2 | Re s > 0 at all six, spread <= 0.1 min Re s (9.9e-6) | MET: spread 9.8e-12 | same |
| A3 | Im s spread <= 1e-6 | MET: 1.0e-10 | same |
| A5 | rfar 1000 and 4000, drop (3,5,0) within 1e-7 of the base | MET: 1e-17, 9.9e-16, 7.3e-11 | same |
| A6 | constraint residual of every eigenvector <= 1e-6 | MET: worst 7.6e-8 | same |
| A7 | five box starts reach the same root within 1e-7 | MET: all within 1.1e-14 | same |
| T1 | each solver mutation moves s by >= 1e-7 or cres >= 1e-6 | `qsign` 0.23, `omega` 3.1e-4, `moncrief` 3.3e-5, `lead` (rfar 100) 2.8e-4 fire; `ell` fires with no converged root; **`kappa` NOT SEEN (1e-14)** | `logs/t10/eval_t10_t1.log` (exit 1) |
| T1b | `kappa` at L = 40 | fires: shift 7.5e-4 (Re 1.5e-5) | `logs/t10/T1b_*.log` |
| T2 | projected float64 shift of Re s <= 1e-6 | MET: Re 1.7e-15, Im 9.7e-16 | `logs/noise/T10_L60_N541.log` |
| T2b | float32 / projected shift in [0.1, 10] | MET: 0.24 (float32 shift 1.1e-7) | same |
| T2c | 2-thread vs 1-thread solve within 10 x projected | MET: 9e-16 (bar 2e-14) | `logs/t10/T2c_t10_2thr.log` |

"Confirmed" (A0-A3, A6): **YES**. The Re s difference to the printed reference (2.7e-10) is larger than the print resolution
(5e-11); it is reported, not interpreted. T1 `kappa` is a limit of the check: at L = 60 the star's scalar field is 8.8e-13, so the
Robin condition has nothing to act on (`kappa` fires at L = 40, T1b, where phi is 1.7e-5 at r = 40).

### alpha_0 = 1.10, l = 2 (follow-on, bars of Addendum 3)

Answer: zero at s = 1.441502e-4 + 0.05283095 i (L = 50, N = 451; `H_L50_N451`), the reference s_1 = 1.4415e-4 + 0.0528 i
(rounded, from the runner's auto-memory of #505) within its print. Re s in [1.4414601e-4, 1.4415023e-4] at all six grid runs,
spread 4.2e-9 (Im 6.9e-9).

| id | acceptance (bar) | result | log |
|---|---|---|---|
| F0 | background ODE residual <= 1e-5; `bgq`, `bglam` >= 1e-3 | MET: 3.7e-12; `bgq` 2.0, `bglam` 11.3 | `logs/background/s110_*.log` |
| F1 | six grid runs converge; abs(Re s - 1.4415e-4) <= 1e-7, abs(Im s - 0.0528) <= 1e-4 | MET: worst 4.0e-9 and 3.1e-5 | `logs/t10/eval_h110.log` |
| F2 | Re s > 0 at all six, spread <= 0.1 min Re s | MET: spread 4.2e-9 (bar 1.4e-5) | same |
| F3 | Im s spread <= 1e-6 | MET: 6.9e-9 | same |
| F5 | rfar 1000 and 4000, drop (3,5,0) within 1e-7 | MET: 3e-16, 9e-16, 3.1e-9 | same |
| F6 | constraint residual <= 1e-6 | MET: worst 6.2e-7 (N = 9 L runs 2.5e-7 to 6.2e-7; N = 12 L runs <= 5.8e-9) | same |
| F7 | five box starts within 1e-7 | MET: all within 9e-16 | same |
| U1 | `qsign`, `omega`, `ell`, `moncrief` fire | all fire: 1.1e-2 (no root), 2.8e-4, 0.29 (no root), 1.5e-6 | same |
| T2 | projected float64 shift of Re s <= 1e-6 | MET: Re 3.6e-16, Im 4.8e-16 | `logs/noise/H_L50_N451.log` |
| T2b | float32 / projected shift in [0.1, 10] | **NOT MET: ratio 0.01** (float32 shift 1.2e-9 vs projected 1.3e-7), exit 1 | same |
| R | `G_L60_N541` at 37ccfaa reproduces 99f79e6 within 1e-12 | MET: identical to the last printed digit | `logs/t10/R_L60_N541_37ccfaa.log` |

"Confirmed at 1.10" (F0-F3, F6): **YES**. T2b is reported as failed: by the T2b rule the linear projection is not trusted at 1.10,
so the float64 roundoff bound of Re s is not established by the projection there (F2, the agreement of six runs over resolution and
radius, is a separate check and is met).

Diagnostic of the T2b failure (Addenda 4 and 4b; bars written first, mutations run first):

| id | question | result |
|---|---|---|
| Q1 | is the response of s to matrix noise linear from 1e-10 to 3.4e-8 (r/r_ref in [1/3, 3]) | MET: r = 3.775 at every eps (`H_L50_N451_scan.log`); mutation `epsscale` gives 1.0e6, fails |
| Q2 | multiplicative noise at 3.4e-8 vs float32 shift | 107 times larger: "structural" |
| Q3 | componentwise noise at 3.4e-8 within [0.1, 10] of float32 shift | NOT MET (89 times larger); hypothesis (b) not supported |
| Q4 | noise only on parts that float32 changes within [0.1, 10] | NOT MET (88.8, `H_L50_N451_mask.log`); 361826 of 361828 nonzero real parts are inexact in float32, so (c) could not hold; mutation `allentries` also 88.8 |

The cause of the small float32 shift (100 times below noise of equal rms in any of the three noise models) is **open**. Q1 shows the
linear response is not the cause. The actual float32 shift is below the projection, so the projection is conservative there; that
does not rescue T2b. At the mini BS and at T10 the same check passes (0.18, 0.24).

### What "two precisions" is, and what it is not

Solves run in complex128 only. The two precisions of the issue are met as (i) two tolerances: N = 9 L and 12 L at three outer radii
(L = 50, 60, 70 at 1.30; 40, 50, 60 at 1.10), rfar 1000, 2000, 4000, two drop rules, five Newton starts; and (ii) a solve with every
matrix entry rounded to float32 (relative 6e-8): at T10 it gives Re s = 9.927027e-5 + 0.01906818 i (Re s > 0, 1.1e-7 from float64) and
at 1.10 Re s = 1.441503e-4 + 0.05283095 i (Re s > 0). At the planted mini BS the float32-rounded run does not resolve the sign of
Re s (shift 3.3e-3 against |Re s| = 5e-5). No extended-precision run exists.

### Not found, not done, limits

- No argument-principle winding count on the box: the code finds one zero by Newton from five starts and does not exclude a second
  zero or a zero outside the box. It reproduces the zero; it does not count zeros.
- T1 `kappa` is not seen at L = 60 (above); the R3 mutation `cdrift` is caught by c6 only (table above); `bglam` could not fire on the
  Lam = 0 planted star and is first exercised at T10 and 1.10.
- The planted mini BS misses its 1e-6 bar at L = 40 (1.44e-6) and meets it at L >= 50 (<= 4e-8); the reference omega is a six-digit
  print (a 5e-7 rounding of omega moves Im s by 5e-7).
- The two codes share the model and the background snapshot: an error in the T10 or 1.10 background itself is common to both. Only
  the ODE check (A0, F0) sees it.
- Corrections to earlier text: Addendum 2 says the scalar tail "is below 1e-9 at r = 50 (phi(50) = 4.1e-9)"; phi(50) = 4.1e-9 is above
  1e-9, and the tail at L = 60 is phi(60) = 8.8e-13. The header says "at most 3 processes"; at most 2 ran at once (load rule). The
  first mini noise run's log header reads `82c84fa+uncommitted` (the `epsscale` edit existed uncommitted, the unmutated path is
  unchanged; committed as 4027dd6). Seed 0 of the first mini noise run differs by 1.2e-10 from the earlier planted run; T2c (2 BLAS
  threads against 1) moves the mini by 1.6e-10, the same size, so summation order explains it as far as this test goes.
- The `launch` header of `H_L50_N451_scan_epsscale_dev.log`, `H_L50_N451_scan.log` and `H_L50_N451_mask_dev.log` does not name the
  script (the launcher recorded it from the mask run on); the tag names the script.

### What was read, beyond the declarations above

After the declarations: the `star_a1.1000.npz` snapshot (profile and B1 only, before the 1.10 runs); the rounded s_1 of #505 from
the runner's auto-memory. No file of #366-#520 was opened, and `polar_solver.py`, `compact_polar*.py`, `winding2*.py`, `taylor_*`
were not opened at any time. The record of what the two codes share is in "Independence record" above and is unchanged.
