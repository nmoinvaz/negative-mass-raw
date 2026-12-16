# I561-rpi5: #554's real-axis code on other backgrounds, #6's D at L2b, #501 at L2d

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/561

Written 2026-12-16, before any run of record. Status words: *numerical evidence* throughout. Nothing here is proved or
certified. Code: branch `wip/i561-ell2-misses` of nmoinvaz/negative-mass, scripts `phase2/nonradial/miss561_*`. #6's
`polar_solver.py`, #501's `indep_polar501*`, #551's route 3, #554's `realaxis554_*` and #560's `ell2cand560_*` are imported
unchanged. #560's raw folder `I560-rpi5` (star copies, R1 and I1 and D1 results of record) and the star files of #533 and
#550 are read, never written; each is checked against the sha256 below.

Order of the issue: task 3, then task 1, then task 2. Each task section below is written before the first run of record of
that task. A section dated later says so.

## Reading of "#541's and #550's third stars"

#541's stored stars (`I541-rpi5/data/bg541_R120.npz`, `bg541_R150.npz`) are the mini star (omega 0.853, M 0.633), not an
alpha_0 = 1.30 or 1.10 star. The only #541-collocation star at alpha_0 = 1.30 is the one #550 built (`I550-rpi5/data/bg/new80.npz`,
R = 80). I read the task as: #529's own star, and #550's collocation star, at 1.30 and at 1.10. #550 built none at 1.10, so one is
built here with #550's `indep_ell3_550_bg.solve_star` unchanged (module constants `SNAP` and `ALPHA_C` set to the 1.10 snapshot
and 1.1 before its modes run; `miss561_build.py`). This reading is flagged in the closing comment.

"#529's own star" is the star #533 used: #529's solver at four levels, Richardson-extrapolated, at the snapshot radii
(`I533-rpi5/data/real/own130.npz`, `own110.npz`). The raw `I529-rpi5/data/real_*_N8000.npz` files are not used: their M is
1.2e-6 from the snapshot (single-level error, #533 README).

| tag | alpha_0 = 1.30 | alpha_0 = 1.10 |
|---|---|---|
| `snap` (stored solve_bvp, tol 1e-8) | `I560-rpi5/needle/stars/snap/star_a1.3000.npz` `1d83afda...bba7d` | `star_a1.1000.npz` `f0fe53fc...262ac9a` |
| `own` (#529's solver, #533's file) | `I533-rpi5/data/real/own130.npz` `2199e583...9419457` | `own110.npz` `f915e3f4...a6d1` |
| `col` (#541's collocation, #550's builder) | `I550-rpi5/data/bg/new80.npz` `a2b25a6f...1634873` | built here, `stars/col110_R80.npz` (sha256 in `logs/stars.sha256` after the build) |

## What the codes and stars share

All task 3 runs use #554's `Star` and estimator and #501's coefficients (`indep_polar501_coef.py`) and background reader
(`indep_polar501_bg.SnapBG`, which hands an npz with key `Y` to `Star529BG`). Task 3 therefore tests the dependence on the
star, not the scattering code. The three stars share the model (Q = -8 pi, Lam = 10240, Mu = Lam^2/4.8) and the lapse
closure nu(0) = 2 ln alpha_c. They differ in method: solve_bvp at tol 1e-8 (snap), a sympy-derived trapezoid collocation with
Richardson extrapolation to order 6 (own, #529), binary128 multi-domain collocation of generated ODEs (col, #541, #550). The
known differences from the snapshot: omega 2e-10 (1.30) and 3.8e-10 (1.10), M 4.9e-8 and 2.7e-8 (#529, #550).

## Task 3: checks, bars, mutations

Every bar is fixed here. A failed check is a result. No bar changes after data are seen. A `dev` run before this README
(`dev/`, not evidence): `miss561_real.py --mode=ident` (own and col 1.30 present, col 1.10 absent) and `--mode=cand --star=own
--cand=L2b`, to see the script run. The dev run's first three ladder members gave eta -2.243142e-11 on the own star
(snapshot: -2.243349e-11); I had seen that number when I wrote the prediction below.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| B1 | col 1.10 build: E2, Hermite midpoint error of the stored nodes (`--mode=herm`) | 1e-12 | `dx` (dense spacing x40) |
| B2 | col 1.10 build: C1 (hp/2, p+8) and C2 (R x1.25), max abs dY, d omega, d M on r <= 60 (`--mode=conv`) | C1 1e-12, C2 1e-9 | `coarse` fires C1 and C2; `tail` fires C2 |
| ID | omega and M of `own` and `col` against the snapshot, per alpha_0; col 1.10 also against own 1.10 | vs snap: 1e-8, 1e-7; col 1.10 vs own 1.10: 1e-9, 1e-8 | `wrongstar` (the 1.10 stars against the 1.30 snapshot) fires; `--colfile=<mutated build>` with the `alpha` build (alpha_c x (1 + 1e-6)) fires the col-vs-own bar |
| RC | the known l = 2 zeros of that alpha_0 (#560's `KNOWN`, three in all) on each new star: eta within max(2 %, 3 spread) of the stored Re s, eta < 0, delay < 0 | as #560's RC | `c_shift` (stored Re s x 1.1) fires |
| R1 | per star and candidate, three width guesses 1e-6, 1e-9, 1e-12: every member eta < 0, \|eta\| > 3 spread, delay < 0 and valid, sigma_0 within the P bar of sigma_T, members agree to 1 % | #560's R1 | `eta_shift` below |
| RV | the ten variants of #554's check at the middle guess: each member passes the R1 member test | #560's RV | |
| ES | `--mutate=eta_shift`: S is multiplied by the factor that moves the pole width of the model from eta to eta + 1e-9 and keeps \|S\| = 1; the estimator then recovers eta' within 2 % of eta + 1e-9 | L2b on snap, own, col: eta' > 0 and delay > 0 (the member test fails, exit 1). L2a on snap: eta' < 0 (exit 0) | itself |

Acceptance (the issue): for each of L2a to L2d on each star, eta < 0 and delay < 0 (R1 and RV pass), or the failing star is
named; L2b's sign flips under ES. The ID, B and RC checks gate the stars: a star that fails ID or RC is reported and its
R1 is shown but not counted.

Exit codes: 0 pass, 1 check failed, 2 crash. A mutated run that should fail exits 1.

Run list of record, in order: B1, B2 (with its mutations), ID (+ mutations), RC on own and col, the eight R1+RV runs
(own and col x L2a to L2d), the ES runs (snap L2b, snap L2a, own L2b, col L2b). At most two processes, nice 10,
`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`.

### Prediction (task 3)

The sign of every candidate survives on both new stars at each alpha_0: eta < 0 and delay < 0. The pole width moves much less
than the pole position: #550 found c03's Re s (3e-8) moving at most 7.8e-14 between stars while Im s moves 1e-9. For L2b
(|eta| 2.2e-11) the expected move is below 1e-13, so the relative change of eta is below 5e-3. A failure would be a width
that moves by a few 1e-11 between two stars that agree in M to 5e-8. ES flips L2b on all three stars and not L2a.

## Task 2 (#501 at L2d)

See the dated section at the end, written before its runs.

## Amendments

### A1 (2026-12-16, task 3): the `tail` mutation of B2 does not fire

B2's mutation table above says `tail` fires C2. The run `conv_col110_tail` exits 0: with `u(R) = -k - 1/R` the C2 and C1 numbers
at r <= 60 are 2.5e-18, against 2.5e-22 for the true tail and a bar of 1e-9. The tail condition acts at R and decays inward as
exp(-2 k (R - r)); at the 1.10 build's R = 80 and the check radius 60 the effect is far below the bar. The bar is not changed.
Reading: B2's firing mutation is `coarse` (C1 and C2 both fire); C2 does not test the tail of the 1.10 build at r <= 60, and the
tail's effect on the stored star there is below 1e-17 by this run.

## Task 1 (#6's D at L2b), written 2026-12-16 before DS, DP and D1 ran

What #560 left: D1 at L2b ran 18 starts (S1 to S6 at the registered second point 1e-6 s, then at 1e-11 and 1e-12), none
converged, ends at Re s about -0.03 or Im s 0.48 to 0.57. Step 1e-13 was not tried, and the starts were #554's guesses, not #501's
roots. #501's roots at (50,451) and (60,541) are 2.15e-11 apart in Im s (`I560-rpi5/runs/I1_L2b.json`), one needle width.

Code: `miss561_d6.py`, three modes. It imports #6 (`compact_polar`, `compact_polar_track502`, rtol 1e-12), #551's `needle_secant` and
`Needle` (`compact_polar_touch551_cls`, route 3) and #560's `ell2cand560_d6` (`load6`, `counts`, the 21-point floor fit at
spacing 1e-14) unchanged. Star: the 1.30 snapshot, hash checked by `ell2cand560_lib.setenv`. #501's two roots are read as
starting points only; the run shares no code with #501.

Why DS comes first: DP plants "the D structure of the real run", and that structure is not known. `--mode=struct` (DS) measures
it before any needle is planted.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| DS | \|D\| profile of #6's D at z50 + d u, u in {+1, -1, +i, -i}, d in 1e-14, 3e-14, ..., 1e-5 (16 offsets, 64 points), 3 repeats at z50, the 21-point floor fit at spacing 1e-14; a fit D = Kc u/sqrt(1 + \|u\|^2), u = (z - p)/w (p, Kc complex, w real, four w starts) to (D_model - D)/(\|D\| + floor) | rms of that residual <= 0.3 | `shuffle` (the D values permuted over the points) must exit 1 |
| DP | planted needle at p = z50, width w = 2.2e-11, plateau K and noise floor/K from DS (K = \|Kc\| of the fit if DS passes, else the median \|D\| at d >= 1e-7), 3 seeds; route 3 from p + r w u, r in 0.1, 1, 2, 5, u in the four directions, second point 1e-11, 1e-12, 1e-13 away | every one of 144 runs ends within max(1e-12, 1e-4 w) = 1e-12 of p with last step <= 1e-10 | `step1e-10` (the registered second point) must exit 1; the issue says it must fail |
| DP2 | the same at the DS-fitted w, if it is outside [0.5, 2] x 2.2e-11 | reported, no bar | |
| D1 | route 3 on #6's D from #501's two roots, second point 1e-11, 1e-12, 1e-13 (6 runs); an end converges if the last step <= 1e-10; it is in B (`ell2cand560_lib.box`, \|Im s - sigma_T\| <= P bar, 0 < Re s <= 10 \|eta_554\|) and \|Re s - 2.2433e-11\| <= 4.5e-13 (#501's Re s and its B_ETA); the 21-point fit at the root gives the floor; FOUND needs \|D\| at the end <= that floor | the issue: a real root with the two conditions and \|D\| at or below the fitted floor, else a reported miss with box counts | `ell` (D at l = 3) must not end FOUND (exit 1) |

DP is a gate: D1 starts after DP ends. If DP fails, D1 is still run and reported, and its class is "unvalidated"; the
registered second point step1e-10 failing is part of the gate. The root of record is the first FOUND end in the order E50 then E60, steps
1e-11, 1e-12, 1e-13. Error bar words: the Re s range over converged ends is a spread over starts, not an enclosure; sign is
"resolved" only if that range is under a tenth of Re s.

Prediction (task 1): #560's route 3 failed from S2, 2e-12 from #501's root, at second points 1e-11 and 1e-12, 6 of 6 runs, while
DP2 passed there at w = 1e-11 and 4e-10. A pure needle of width 2.2e-11 with the plateau and noise of the #551 plant would
therefore not have failed. I predict DS shows a profile the model does not describe well (fit rms above 0.3, or a fitted
w far from 2.2e-11), DP passes for second points up to a width and fails at 5 w for a sigmoid (the secant overshoots on the
plateau), and D1 ends NOT FOUND with a reported box count. I have no model of why #560's runs failed; DS is meant to say.

Run order: DS, DS shuffle, DP, DP step1e-10, then D1 and D1 ell. At most two processes, nice 10.


## Task 2 (#501 at L2d), written 2026-12-16 before PD and I1 ran

What #560 left: I1 at L2d ran six starts at (50,451), 30 iterations each, none converged: last steps 2.7e-9 to 2.4e-8, Re s from
2.2e-9 to 3e-8 (`I560-rpi5/runs/I1_L2d.json`). #6's D has a root there, 2.1303785e-8 + 0.56332329136 i with |D| 1.7e-11 and last
step 4.8e-15 (`D1_L2d.json`). The issue's reading: a floor of the (50,451) cell, or a missing zero.

Code: `miss561_ip.py`. It imports #560's `ell2cand560_ip` (`make`, `run_start`, `gate_ic`, constants `TOL` 1e-13, `MAXIT` 30,
`BAR_LAST` 1e-12, `MOVE` 1e-4) and `indep_polar501` (`Problem`, `cheb_half`, `solve`) unchanged. #6's root is a starting point
only; the run shares no code with #6. B_STAB2 (from #560's IC) is printed, not barred.

PD, the planted check on the discretization. The radial s-wave `psi'' + 2 psi'/r = (kq(s)^2 + V) psi` with the Poeschl-Teller
well `V = -lam (lam + 1) sech^2(r/a)/a^2`, a = 2, is two fields (psi, chi = psi'/r) on #501's half Gauss-Lobatto grid
(`cheb_half`, r = L x), with #501's Yukawa Robin row `psi' = (-kq - 1/L) psi` at node 0 in place of chi's equation there, and
the other five of the 7 fields the identity (the `solve` of #501 is hard-coded to 7 nh unknowns). `kq(s) = sqrt(1 - (omega - i
s)^2)` with the 1.10 snapshot's omega. The odd bound state `u = r psi = sinh(r/a)/cosh(r/a)^lam` has decay constant (lam - 1)/a,
so lam = 1 + kq(p) a puts a zero of the matrix at s = p exactly (up to the error of the grid and of the exterior row, which is
exact for V = 0 beyond L and V is below 1e-20 at L = 50). p = 2e-8 + 0.563323264 i, so kq = 0.105, the near-threshold value of L2d, and
the Robin row has the same steep s dependence (dkq/ds about 9.5). The planted pole is not #6's root and not a #501 root.

What PD tests and what it cannot: the grid, the half-grid differentiation matrix with parity, the Robin row at kq of 0.105, and
the bordered Newton with its central difference h = 1e-6 max(|s|, 1e-3) at Im s 0.563, down to 1e-12 in s. It does not contain
the Zerilli row (Riccati at rtol 1e-13), the seven-field coefficients or the background. A floor from those is not seen by PD;
a real-run floor with a passing PD points there. Shared with #501: `cheb_half`, `solve`, the formula for kq (retyped).

| id | check | bar | `--mutate=` |
|---|---|---|---|
| PD | planted pole p at (L, N) = (50,451), (60,541), (70,641); starts p + d, p - i d for d in 1e-7, 1e-9 (12 runs); Newton `tol` 1e-13, 30 iterations | every run: \|s - p\| <= 1e-12 and last step <= 1e-12 | `grid` (N = 101, one cell, 4 runs) must exit 1; `kappa` (kq -> -kq, one cell) must exit 1; `offp` (p declared 1e-9 off, one cell) must exit 1 |
| I1 | #501 on the real operator, 1.10 snapshot, `drop` (3,5,1), rfar 2000, at (60,541) and (70,641): six starts each, #6's root z6 + {0, 1e-8, -1e-8, 1e-8 i, -1e-8 i, 1e-9 + 1e-9 i}; Newton `tol` 1e-13, 30 iterations | the issue: last step <= 1e-12 from every start (12 of 12); every end in B (`ell2cand560_lib.box`); Re s range over the 12 ends under a tenth of the mean Re s, mean Re s > 0 | `ell` (l = 3 in the operator; `--nstart=2` runs the first two starts of each cell) must exit 1 |
| I1 ell | #501 at (60,541) with `ell` from the first converged root of I1 | the end moves by more than 1e-4 or is lost | |

PD is a gate: I1 starts after PD ends. If PD fails, I1 is run once and reported as unvalidated. The root of record is the mean of the
12 ends, and the error bar is the Re s range of those ends: a spread over starts and over the two cells, not an enclosure. Re s
against |eta_554| is printed, not barred.

Prediction (task 2): PD passes at all three cells (the toy has no noise source), and the `grid`, `kappa` and `offp` mutations fire.
I1 does not reach last step <= 1e-12 from every start, because #560's six starts stopped at 1e-9 to 1e-8 and #501's Newton shows no
sign of a cause that a larger L or N removes; I give a 60 % chance that the (60,541) and (70,641) ends still scatter at 1e-8 in
Re s. If so the verdict is "floor" (NOT FOUND or FOUND-UNRESOLVED with the counts), the same as #560's. If all 12 converge the
class is FOUND and the zero is confirmed by #501 as well as #554 and #6.

Run order: PD (12 runs), the three PD mutations, I1 (12 starts, then the one-start `ell` check), I1 with `--mutate=ell --nstart=2`.
At most two processes, nice 10.

Queue: tasks 1 and 2 share one job list (`scripts/jobs_t1.txt`: DS, PD, DS_shuffle, DP, DP_step1e-10, PD_grid, PD_kappa, PD_offp, D1, I1,
D1_ell, I1_ell), so the two workers interleave; the dependencies above are unchanged (DP and D1 on DS and DP, I1 on PD).


## Task 1 results so far (2026-12-16, written while D1 runs, before D1 ends) and amendment A2

DS FAIL: fit rms 0.688 (bar 0.3), fitted w 1.9e-14 and p - z50 = -1.0e-9, both outside the range the fit was started in
(`logs/DS.log`). `|D|` at z50 is 1.5435e-3, 5.2 % under the plateau 1.629e-3, and the phase turns by pi on +Im between 3e-10 and
1e-9 (|D| 1.418e-3 at 3e-10, 1.401e-3 at 1e-9), so #6's D has no zero at #501's root. DS_shuffle was skipped (exit 99): it was queued
on DS = 0, and a mutation cannot show that a check can fail once the check already fails on the real profile.

DP FAIL: 36 of 144 barred runs fail (`runs/DP.json`). Every failing run starts on the +Im or -Im axis at 2 w or 5 w, 3 steps x 2 x 2
x 3 seeds = 36, 42 evaluations each, ends 1e-8 to 1e-5 off. All 72 runs from 0.1 w and 1 w pass, and all 36 runs from +-Re at 2 w
and 5 w pass. The registered step 1e-10 also fails (12 of 48), so its firing does not show the choice of step matters.

Cause, stated before any variant: `needle_secant` puts its second point at s0 + step s0/|s0|, and s0/|s0| is +i to 1e-10 for Re s0
<< Im s0. The iteration is a one-dimensional secant along the Im axis. On that axis the planted D is i K y/sqrt(1 + y^2) (y in
units of w), which saturates; Newton on y/sqrt(1 + y^2) maps y to -y^3, so the basin is |y| < 1, and a secant with a finite step
behaves the same. A real offset is turned into a real shift by the complex ratio, so +-Re starts converge from any distance. The
bar "from starts up to 5 w away" is therefore not reachable by this iteration at any step, for a plant of this saturating form.

D1 is run as registered (class "unvalidated"). Prediction, before D1 ends: NOT FOUND, 6 of 6 ends not converged or outside B,
because the DS profile puts the phase turn of #6's D about 5e-10 above z50 on the Im axis, which is several needle widths if w is
2e-10 as the |D| dip suggests, outside the |y| < 1 basin.

A2: refit of the stored DS profile, no new D evaluation. `miss561_refit.py --ds=runs/DS.json [--mutate=shuffle]` uses DS's model
(D = Kc u/sqrt(1 + |u|^2), u = (z - p)/w), residual and bar (rms <= 0.3) with a start grid in place of DS's four starts: p - z50 in
{-3e-9, -1e-9, -3e-10, 0, 3e-10, 1e-9, 3e-9}^2 (49 points) x w in {1e-11, 1e-10, 3e-10, 1e-9} (196 fits). Reported: best rms, w, p - z50,
|p - z50|/w, the number of starts within 5 % of the best rms. If rms <= 0.3 the DS failure came from its start grid and not from the
model, and a plant at the fitted structure is a follow-up (not run here). If not, the isotropic needle does not describe the profile.
`--mutate=shuffle` (D permuted over the 64 points) must end above 0.3. A fit over a profile is a spread over fit choices, not an
enclosure, and it does not decide the sign of Re s at 2.2e-11. It is a diagnostic of a failed check; DS stays FAIL in the record.
Run when a worker is idle, to stay within two processes.

A2 control R0 (written before the refit ran): the same code with DS's own four starts must reproduce DS's stored rms 0.688 within a
relative 1e-6, else the refit is not DS's model and its result is void. The refit exits 0 only if R0 holds and the best rms <= 0.3.

## Results of D1, PD, I1 and the A2 refit (2026-12-16, written after the runs; no bar above was changed)

D1 (unvalidated, DP failed): NOT FOUND, 0 of 6 converged, 0 in B. E50 ends at Re s -2.9e-2, +2.7e-5 (last step 8e-5) and -3.0e-2
(steps 1e-11, 1e-12, 1e-13); E60 ends at Re s -2.1e-6, -1.7e-6, -1.6e-6 with |D| at the plateau 1.63e-3 (last steps 4e-6 to 5e-6).

PD passes (12 of 12, |s - p| <= 1.1e-15, last step <= 2.3e-16, at most 3 iterations); `grid` ends 1.2e-3 off, `kappa` 2.4e-2 off, `offp` 1.0e-9 off (all exit 1).
I1: NOT FOUND, 0 of 12 converged. (60,541) ends at Re s 1.24e-5 to 1.72e-5, Im s within 5e-6 of sigma_T, last steps 4e-6 to 1e-5
after 30 iterations; (70,641) ends at Re s -9.2e-3 to +3.0e-2, last steps 9e-7 to 6e-5. I1 ell (4 starts) ends not converged, so its exit 1
is not the registered "the end moves": there was no converged root to move. The floor in Re s at (60,541) is ~1e-5, 700 times the
expected Re s 2.13e-8, and it grows at the finer grid, while PD recovers a planted pole to 1e-15 on the same grids.

A2 limit, found when writing the note: the A2 minima sit on their start-grid values of the Im offset to four digits (1.000e-9,
3.000e-10, 3.000e-9), so MINPACK did not move p along Im. `miss561_refit.py --pscan` (diagnostic, no bar, no new D evaluation; log
`logs/REFIT_pscan.log`, `runs/REFIT_pscan.json`) holds the Im offset of p fixed and fits the Re offset, w and Kc: rms 0.269 at 2e-10,
0.067 at 4e-10, 0.0178 at 6e-10, 0.0094 at 7e-10, 0.0283 at 8e-10, 0.132 at 1e-9, 0.260 at 2e-9. The profile puts the zero of #6's D
at about 7e-10 i above #501's root (w ~2e-10), not at 1e-9 i, and A2's reported 1.0e-9 i is a stuck start, not a minimum. The
"2.87 widths" quoted above is therefore replaced by about 3 widths (7e-10 / 2.1e-10 = 3.3) in the note. A fit over a profile is a
spread over fit choices, not an enclosure.
