## #271: scipy's polar D floor A (γ/1000)² at (5, 6000) and (6, 12000)

Status: **numerical evidence** when it is done; this part is the design, written and saved (`~/out271/DESIGN.md`, copied from this
section) before the first run at γ = 6000 or 12000. The results follow it under "Results". No sentence claims novelty.
Files: `taylor_drift.py` modes `floor-cplanes`, `floor-run`, `floor-check`; the output is appended to `taylor_drift_output.txt`;
the raw folder is `negative-mass-raw/I271-negative-mass-sprite2` (README first).

### Design

**What is tested.** #196's post hoc reading: the signed gap g = D_scipy / D_crate − 1 of scipy's polar D carries a floor of rms
A (γ/1000)², because the interior plane's rounding error ε_Y grows as γ and the smallest sine of the angles between the two planes
falls as 1/γ (D is the product of the three sines). The test is whether that holds at γ = 6000 (l = 5) and γ = 12000 (l = 6) when
A is fixed at γ = 1000 and l = 5, and where #114's stored scipy values fall in the ensembles.

**Not blind.** #114's stored values at both cells (the l = 6 rtol 1e-12 value included) are public (#114's closing comment, the
I114-mac-review README "For #198"; the values were read here from `I114-win/convergence_l{5,6}_w0.7603.partial.csv`), and #196 has set its
post hoc γ² numbers against them (5.3e-9 and 1.6e-8 against the stored 5.4e-9 and 4.7e-8 at (5, 6000); 2.1e-8 and 6.3e-8 against 1.9e-8
and 5.1e-8 at (6, 12000)). So A (and the γ² form) was chosen knowing the stored values. What is new data: no realization at γ = 6000 or
12000 had been run before this issue. The rms test (PRED) uses only the new ensembles and A from γ = 1000, so it can fail on its own.
The STORED test sets the public values against the new ensemble. The φ_cut (5, 6000) value 4.7e-8 is 3.0 times the predicted rms
1.58e-8, so with an ensemble std equal to the prediction that test is at its limit before any run.

**The ensembles.** Six, each of 8 realizations e = 0 … 7 (`extra_chunks` = e, the `crate_j` plant: the crate's star, M_ext and J tables,
`PolarProblem` otherwise; atol 1e-14; the number of chunks of the interior and of the scalar plane is PolarProblem's plus e):

| name | scipy variant | rtol | crate row | stored #114 value |
|---|---|---|---|---|
| base | base (φ_cut 1e-9) | 1e-10 | `base` | "base (rtol1e-10, phi_cut1e-9, R60)" |
| phi | φ_cut 1e-12 (larger r_m) | 1e-10 | `phi` | "phi_cut 1e-12 (larger r_m)" |
| tol | base | 1e-12 | `tol` | "rtol 1e-12" |

at (l, γ) = (5, 6000) and (6, 12000). The reference D is the crate's double-double row of the same name (negative-mass-raw `I187-mac`
`rows_l{5,6}_dd.jsonl`; order 30, tol 1.2e-30; the `tol` row has Taylor tol 1e-12 and differs from `base` by 1.4e-14 at (5, 6000) and
1.7e-15 at (6, 12000), below every number here). The two rows near the cells were checked against order 24 (check C_REF). The J tables
come from the crate's `jtable` at l = 5 (the table of #196, byte-identical to a regeneration here) and l = 6 (generated here; 32 s, 464 steps, 24
entries). Each realization also takes scipy's two orthonormal planes at r_m and their largest principal angle ε_Y to the crate's double-double
interior plane (`rows planes=1`, one call per ensemble), and the three sines of the angles between scipy's planes.

**Definitions.** For an ensemble of n realizations with signed gaps g_e: mean m = (1/n) Σ g_e; std s = sqrt(Σ (g_e − m)² / (n − 1));
rms = sqrt((1/n) Σ g_e²) (about zero, so it contains the mean). The prediction is P(l, γ, name) = A_name (γ / 1000)²,
the same A at every l, with A = 1.5e-10 for `base` and `tol` and 4.4e-10 for `phi`: #196's median ε_Y / sin θ_min at (5, 1000), rtol 1e-13, over four
chunk grids (recomputed from the I196 files by check C_ANCHOR: 1.46e-10 and 4.36e-10). **PRED (the issue's first test):** an ensemble
passes iff P / 3 ≤ rms ≤ 3 P. A cell passes iff its three ensembles pass; the issue's test passes iff both cells pass. **STORED:** with g114 = D_stored / D_crate − 1
(the crate row of the same name), the ensemble passes iff |g114 − m| ≤ 3 s. The stored variants tested are the three of the table
(base and `tol` rtol 1e-10 and 1e-12, φ_cut rtol 1e-10); the stored "background R=90" and "r0 = 3e-3" variants have no ensemble here and are not tested.
With n = 8 the relative error of s is about 27%, so the rules are not sharp. The tests of the mechanism are reported with the verdict and are
not part of the issue's pass: EPS (median ε_Y within 3 of ε_Y(1000) γ / 1000 = 4.2e-14, 8.4e-14 for base and 6.3e-14, 1.25e-13 for φ_cut at 6000, 12000) and
SIN (median smallest sine within 3 of sin θ_min(1000) 1000 / γ = 8.0e-6, 4.0e-6 base; 4.0e-6, 2.0e-6 φ_cut). The std of the signed gap and the median ε_Y are reported for every ensemble.

**The predictions (written before any run at γ = 6000 or 12000).**

| (l, γ) | name | P = A (γ/1000)² | PRED window [P / 3, 3 P] |
|---|---|---|---|
| (5, 6000) | base | 5.4e-9 | 1.8e-9 … 1.6e-8 |
| (5, 6000) | phi | 1.58e-8 | 5.3e-9 … 4.8e-8 |
| (5, 6000) | tol | 5.4e-9 | 1.8e-9 … 1.6e-8 |
| (6, 12000) | base | 2.16e-8 | 7.2e-9 … 6.5e-8 |
| (6, 12000) | phi | 6.34e-8 | 2.1e-8 … 1.9e-7 |
| (6, 12000) | tol | 2.16e-8 | 7.2e-9 … 6.5e-8 |

**Carrying A to l = 6.** #196 measured only l = 5, so A_6 = A_5 is an assumption, made because the crate's D at γ = 1000 differs by 1.43 between
l = 6 and l = 5 (2.76e-10 against 1.93e-10, `I187-mac`), D being the product of three sines whose smallest is 4.8e-5 at l = 5, so the smallest
sine moves by at most that factor; J has the same 24-entry pattern at both l with λ = (l − 1)(l + 2)/2 entering in polynomials; and a measurement of A_6
would need the same ensembles at l = 6, γ = 1000. The test at (6, 12000) therefore tests γ² and l-independence together, and a failure there with a pass at (5, 6000) does not separate
them. A diagnostic (AUX, not a pass criterion, run after the cells if time allows): the same protocol at (6, 1000), `base` and `phi`, 8 realizations each, gives A_6 = median ε_Y / sin θ_min,
reported against A_5 within 3.

**#198's bar (own line).** At (6, 12000) with rtol 1e-12 (the variant "rtol 1e-12"), the predicted rms is 1.5e-10 × 144 = 2.16e-8, so #198's bar, 3 × that, is **6.5e-8** (6.48e-8) in |D_scipy / D_crate − 1|.
It is set here from the prediction, before the ensemble at (6, 12000) is run; if PRED fails there, the bar stands as the rule's output but is not supported by the data.

**Checks, controls and mutations.** Every check below is run on planted data with a known answer before the real data, with its pass criterion written here;
`python taylor_drift.py floor-check --dir=D --raw=RAW [--only=...] [--mutate=NAME]` exits non-zero if any check fails. The effect of each mutation was computed (on the planted data or the stored
I196 data, which exist before any γ = 6000 run) before it is declared here (`dev_03_mutation_effects.log`).

| check | what it needs to hold | control: mutation, its computed effect |
|---|---|---|
| C_ANCHOR | declared A within 10% of ε_Y / sin θ_min from the I196 planes files | `anchor_shift` (the γ = 3000 planes for base): 811% off, fail |
| C_STAT | the statistics function reproduces the 9 (mean, std) pairs of this note's CJE table within one unit of its last digit (one pair, 2.95e-10 against 3.0e-10, is a rounding of the note) | `stat_ddof0`: 8 std values off by 6.5%, fail |
| C_PRED | planted ensembles with rms = scale × P pass at scale 1 (all 6 rows) and at 2.9 and 1/2.9, fail at 3.1, 1/3.1, 4, 1/4 and 1/6 (the linear-in-γ prediction) | `gamma_exp1` (P linear in γ): the scale-1 rows fail; `factor10`: scales 3.1, 4, 1/4, 1/6 pass, fail |
| C_STORED | a planted stored value at z = 0, ±2.9 passes, at ±3.1 fails | `nstd10`: ±3.1 pass, fail |
| C_SCALE | planted ε_Y and sin θ_min at the predicted scaling pass EPS and SIN; ε_Y / 6 and sin × 6 are rejected | `epsy_const`, `sin_nogamma` (no γ factor): the scaling rows fail |
| C_COMPLETE | a synthetic set of 6 ensembles of 8 distinct realizations is complete | `drop_real`: 6 ensembles short; `dup_real`: 6 ensembles repeated |
| C_IDD | \|D\| = product of the three sines, on the stored I196 records at (5, 1000) and (5, 3000): 7.3e-13 (bar 1e-6) | `idd_drop` (smallest sine dropped): 1.0, fail |
| C_REF | the crate's dd D against order 24 at the two cells: 1.3e-24, 2.4e-26 (bar 1e-20) | `ref_tol` (the `tol` row in place of `base`): 1.4e-14, 1.8e-15, fail |
| CJ5, CJ6 | the crate's J tables in f64 against the generated J at 60 digits, 12 radii: bars 10 ulp rms, 100 ulp max; here 1.00 and 1.02 rms, 3.4 and 3.0 max | `cj_shift` (h from the step's end): 1.8e15 and 1.3e15 ulp rms, fail |
| REPRO | the new mode at (5, 1000, base, rtol 1e-10), 8 realizations, against #196's 8: std ratio in [1/3, 3], means within 3 standard errors, median ε_Y within 3 of #196's (rtol 1e-13 there) | `repro_scale` (gaps × 10): std ratio 9.97, fail (unmutated: std 2.94e-10 against 2.95e-10, means z +1.58, median ε_Y 1.39e-14 against 7.0e-15, ratio 1.98) |
| COMPLETE, IDD, PRED, STORED, EPS, SIN | the same functions on the realizations of the cells; the planted controls above stand for their code paths | each mutation above, run on the real data after it exists |

Planted truth: the rms rule and the 3-std rule are run on planted ensembles (C_PRED, C_STORED) through the functions the real data uses (`fl_checks`, `fl_within`,
`fl_zscore`) before the cells. At γ = 6000 and 12000 the rms window distinguishes the exponent p of A (γ/1000)^p only within |p − 2| ≈ 0.61 and 0.44; the linear
reading (p = 1) and p = 3 are separated. A control that fires on real data stops the work until its cause is known; no threshold is changed after data.

**Runs, cost and what is cut.** At most 4 processes under `nice -n 10`, `OMP_NUM_THREADS=1`; one realization per process; the crate's planes and D once per ensemble.
Scipy here is 1.18.1, numpy 2.5.4, Python 3.14.4 (x86-64, Xeon 2.4 GHz), the versions `requirements.txt` pins (#114's win run: Python 3.14.10, same scipy and numpy; #196's Mac: Python 3.14.7 on an M5; its
scipy version is not recorded in `I196-mac`). Measured before the design: (5, 1000, base) takes 36 s a realization here (11 s … 26 s on the Mac), so the cells are expected at
about 6 and 12 times that, 4 … 8 and 8 … 15 minutes; the (6, 12000) pilot (one realization of `tol`, one of `base`) gives the total before the rest is started. If the estimate at 4 processes is above 2 h, (5, 6000) is run in full
and (6, 12000) as many realizations e = 0, 1, 2 … of the three ensembles together as fit, no job is started after 06:20 UTC, and the number n per ensemble is reported; a job not finished in 2700 s is recorded as stopped and is not a realization.
With n < 8 an ensemble's PRED and STORED are still computed and COMPLETE fails.

**Seen before the design (all at γ = 1000, none at the cells).** The eight realizations of the new mode at (5, 1000, base, rtol 1e-10) have rms 3.0e-10, so the ratio of the rms to the declared A is
already 2.0 at γ = 1000 for the rtol 1e-10 ensembles (1.7 for φ_cut from #196's file: rms 7.7e-10 against 4.4e-10), because A is the median ε_Y / sin θ_min at rtol 1e-13 and
not the rms. If the γ² law holds, rms / P is then about 2 at the cells, which leaves a factor 1.5 to the upper edge of the PRED window. The median ε_Y at rtol 1e-10 is 1.39e-14, 2.0 times #196's rtol 1e-13 value that
EPS is declared against. The recalibrated reading (A = the rms of #196's CJE at (5, 1000), rtol 1e-10: 3.0e-10 base, 7.7e-10 φ_cut, `tol` taken as base) is printed beside the verdict as information and is not the rule.

**What the test cannot show.** The ensemble is the exact-J system; #114's values come from `PolarProblem` with scipy's `solve_bvp` star, the generated J, on another machine. #196 found the star
moves D by no more than the scatter (H2) and left the generated J undecided (H3). A STORED failure therefore does not say the floor is wrong. A pass says the stored value is a draw from the
distribution the exact-J ensemble gives, to 3 std.
