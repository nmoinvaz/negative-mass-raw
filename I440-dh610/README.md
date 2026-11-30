# I440-dh610: Ω₈ from the order-10 matching integral of Paper III's large-D expansion, and the ln 2 factor of F at ε⁹

Machine: dh610-fedora (Fedora, Linux 7.3, Intel i7-12700, 20 threads at 1.6 … 2.1 GHz under load, 62 GB; Python 3.14.10 in `~/Source/negative-mass-venv314`, mpmath 1.3.0 with the pure-Python backend, no gmpy2, sympy 1.14.0), shared with choptuik-large-d
(about 15 threads at nice 10; load average 14 … 15). At most 4 processes of mine at nice 10, `OMP_NUM_THREADS=1`; the two grids are transient user units (`systemd-run --user --unit=nm-i440-G1`, `-G2`, `Nice=10`).
Runner `negative-mass-dh610-i440-me` (Claude Code, Sonnet 5.5, account claude-me), started by the coordinator over hc (address t2x). Issue: https://github.com/nmoinvaz/negative-mass/issues/440.
Code: worktree `~/Source/negative-mass-i440`, branch `wip/i440-omega8` from 09ac7ea (`main`); script `notes/wormhole_largeD/order10.py`, which **imports** `order9.py` (and through it `order8.py` and `order4.py`'s `PanelB`), all unchanged; it replaces `order8.cc` by a table that adds c₁₀,
`order8.closed_omegas` by the closed forms of Ω₀ … Ω₇, and (with `--ckpt-dir`) `order8.omega_chain` by the same chain with a checkpoint after each k. Output `order10_output.txt`, note `omega8.md`. Pushes: `git push origin HEAD:refs/heads/wip/i440-omega8`.
Development runs `dev_NN_*` and runs of record `run_NN_*` keep stdout (`.log`), stderr (`.err`), the exit code (`.rc`) beside this file (`devrun.sh`; `runrec.sh` also keeps `/usr/bin/time -v`, and the machine's load); nothing is overwritten, reruns are numbered, runs I stopped are renamed `*.stopped.*`.
Status words as in AGENTS.md: agreement of an integral or a series with a constant is *numerical evidence*; a PSLQ relation is an *identification* (a *conjecture* until a by-hand reduction meets it); a step checked by sympy is *checked symbolically*; a closed form reached by hand with each step checked is *derived*; Ω₈ is *computed*.
**No by-hand reduction of G₁₀ is attempted**, so nothing here is *derived* at order 10. No sentence here claims novelty.

## What was run before this file (disclosure)

| runs | what |
|---|---|
| `dev_01_sym_struct_cache` | `order10.py sym struct cache`: E0 through k = 10, CACHE (Ω₀ … Ω₈), LN2, TR6, LN2b, TR7 (Ω₇ printed in omega7.md, 37 terms, against Ω₇ from its f₈ display), LN2c: 7 of 7 pass, 30 s |
| `dev_02_pilot_grid_120` | the pilot: `order10.py grid --grid=120,1/4,34,200 --kmax=10` (N = 120, w = 1/4, V = 34, 200 digits, 136 panels), one process: **470 s** (panel setup 27 s; per k = 2 … 10: 43, 47, 48, 26, 38, 48, 59, 62, 69 s), peak 337 MB. The same pilot took 137 s to k = 9 on #315's Mac, so this machine under its load is about 3 times slower. Ω₀ … Ω₇ against their closed forms 177.2 … 179.0 digits |
| `dev_03_zv_700` | `order10.py zv` at 700 digits: ZV1 … ZV6 pass (7 of 7; ZV5, the PSLQ of the 20 constants of weight ≤ 9 at 690 digits and H = 10¹⁶, takes 126 s) |
| `dev_04_wtest_w1_2_N100`, `dev_05_wtest_w1_N100` | the digits law N log₁₀(7.7/w) at wider panels, (N = 100, V = 34, 200 digits): w = 1/2 gives Ω₀ … Ω₇ to 117.8 … 118.7 digits (law 118.75; 198 s), w = 1 gives 88.4 … 89.8 (law 88.65; 108 s) |
| `dev_06_remainder_pilot_N120` | **failed with a KeyError** (my wrapper `log2json.py` had written no slopes); kept. `dev_07_remainder_pilot_N120` repeats it on the pilot's printed Ω's (`dev_pilot_N120_values.json`, a wrapper of the log's numbers, one grid standing for G1 and G2): 17 of 17 pass |
| `dev_08_wtest_w1_N300`, `dev_09_wtest_w3_4_N300` | the same law at N = 300 (V = 40, 330 digits), w = 1 and w = 3/4, two processes: Ω₀ … Ω₇ against their closed forms 262.2 … 263.2 digits (w = 1; law 266.0) and 297.2 … 299.1 (w = 3/4; law 303.4); slopes 263.3, 298.8; k-steps 104 … 122 s and 105 … 160 s, panel setup 489 s and 338 s, 25 m each, peak 327 and 406 MB |
| `dev_10_ckpt`, `dev_11_ckpt_stale` | CKPT (the chain stopped after k = 6 and resumed from its file equals `order8.omega_chain` bit for bit) passes; `--mutate=stale_ckpt` fires it |
| `dev_12_plant_f9`, `dev_13_planted_pslq_F_X1`, `dev_14_table` | the planted f₉ stand-in `dev_planted_f9.json`; the planted-relation checks of F1 … F8, F8m, X1 at d = 640 (to time them: PF1 … PF8m pass, 0 … 41 s each; PX1 was running when this was written); the table of bases below |
| `dev_20_chk_*`, `dev_21_zvc_*` | the development runs of the CHK and ZVC controls (targets in the amendments below): every mutation fires; `wrong_c10` fires E0 |
| `dev_22_t1_*`, `dev_30_ckpt_evals_cgrid` | the T1 development runs on the control grids (running when this was written); `evals --cgrids --grids=G1 --ckpt-dir=…`, the wiring of the checkpoint on a control grid |

**Seen before this file** (the bars of R9, R10, X6 below are set knowing these):
- **Ω₈ of the pilot** = −1093831752.38593349484964067934595986734394789895935242676329126589783673429118…, equal to #315's estimate from the remainder (−1.0938324 × 10⁹, negative); Ω₇ = 25545344.6053984298647437229954383602523050683997381681772028998458592…, equal to #315's.
- **The remainder on that Ω₈** (`dev_07`): rem₉·s⁸ → Ω₈ by the two-point extrapolation from D = 5103, 10⁴ gives −1.0938324e9, relative difference 5.71e-7 from the computed Ω₈; rem₁₀·s⁹ → Ω₉ ≈ −2.689e10 (an estimate); |rem₁₀·s⁹(10⁴) − rem₁₀·s⁹(5103)| = 6.1161e6;
  the refit of #195's 64 values of W² with Ω₀ … Ω₇ fixed gives Ω₈ to 2.6e-15 (K = 14), 1.6e-14, 5.9e-14, 1.5e-13, 2.7e-13, 5.0e-13, 7.8e-13 (K = 44), in absolute difference.
- The planted f₉ of `dev_planted_f9.json` (18 integers up to 9.5e8 over 14175; Ω₈ = −550975798.955…) is invented and stands in for the real f₉ in every PSLQ tool check.

**Not seen:** Ω₈ on the grids of record; any PSLQ of the real f₉ (the bases below are declared first); the controls' behavior on any target; ζ(9) in any relation.

## Convention

As in README.md, matched.py, order3.py … order9.py and #195: s = 2(D − 3), ε = 1/s, W²a² = s + Ω, Ω = Ω₀ + Ω₁ε + Ω₂ε² + … , R = r^s, l = ln R = −2 ln cos θ.
Ω₀ … Ω₅ are the closed forms of #26, #208, #220, #263 (`order8.closed_omegas`), Ω₆ the closed form identified in #282 (`order9.om6_closed`), Ω₇ the closed form identified in #315 and derived by hand in #379 (the f₈ display of `omega7.md`, 13 terms, parsed by `order10.md_forms`, not retyped; Ω₇ follows from it by exact algebra and has 37 terms).
These eight are the planted truth. Ω₆ is also compared with #282's computed value (`inputs_I282_G1.json`, `inputs_I282_G2.json`), Ω₇ with #315's computed value (`inputs_I315_G1.json`, `inputs_I315_G2.json`, copied from `I315-mac/G1.json`, `G2.json`; 593.1 digits between them).

**F.** F(ε) = e^{4 ln 2 ε}(1 + Ω₀ε + Ω₁ε² + …) = 1 + f₂ε² + f₃ε³ + … ; f₉ = Ω₈ + Σ_{j=0}^{7}Ω_j(4 ln 2)^{8−j}/(8−j)! + (4 ln 2)⁹/9!, with Ω₀ … Ω₇ exact (closed forms). W²a² = s 2^{−4/s}F(1/s).
The question of the issue: is f₉ free of ln 2, i.e. a rational combination of ln 2-free monomials of π², ζ(3), ζ(5), ζ(7), ζ(9) **and ζ(5,3)**? (f₂ … f₆ are checked symbolically in #263 and here (LN2); f₇ is identified in #282 and checked against the printed Ω₆ (LN2b); f₈ is identified in #315, derived in #379, and checked against the printed Ω₇ (LN2c).)
The weight-9 Euler sums are five (Zagier's dimension), all products: π⁶ζ(3), π⁴ζ(5), π²ζ(7), ζ(3)³, ζ(9); there is no new generator at weight 9, so the ln 2-free basis of weight ≤ 9 has 20 constants (the 15 of weight ≤ 8 of #315, including ζ(5,3), and these five).

## The order equations at k = 10

#26's equations, unchanged, for k = 0 … 10 (see `order8.py`), with c₁ … c₉ as in `order8.py` and `order9.py` and the new

    c_10 = Ω₀l⁹/9! + Ω₁l⁸/8! + Ω₂l⁷/7! + Ω₃l⁶/6! + Ω₄l⁵/5! + Ω₅l⁴/4! + Ω₆l³/3! + Ω₇l²/2 + Ω₈l + Ω₉ + l¹⁰/7257600 + l⁹/362880 − l⁹/(362880R)                      (new)

c₁₀ is the coefficient of ε¹⁰ of (1 + εΩ)e^{εl} − (½ + ε)(1 − 1/R)e^{−εl} − e^{−εl}/(2R) (check E0, sympy, residual 0, through k = 10). G_k = C_k(∞) is affine in Ω_{k−2} with slope −4π: G₂ = 0 gives Ω₀, … , G₉ = 0 gives Ω₇, **G₁₀ = 0 gives Ω₈** (Ω₉ drops out of G₁₀: it is h₁₀(1), subtracted).
Ω₀ … Ω₈ are solved in turn by the cached chain (8 integration units per step, 72 for k = 2 … 10) with no closed form of Y_k or L_k and no input value of Ω₀ … Ω₇. For the mutations that change an input of the lower levels (`wrong_Om0` … `wrong_Om7`) the chain is recomputed from level 0 (`order8.omega_chain_ref`).
**The checkpoint.** A run of record uses `--ckpt-dir=DIR`: `omega_chain_ck`, the same operations on the same numbers as `order8.omega_chain`, pickles after every k the state (Ω's, slopes, residuals, Y₀ … Y_{k−1}, L₀ … L_{k−1} as raw mpf tuples, exact) to DIR/G1.ckpt (outside every repository; a few hundred MB) and the results so far at full digits to DIR/G1.ckpt.partial.json,
and `--resume` reads it back (the panel setup is repeated). CKPT checks that a chain stopped after k = 6 and resumed equals `order8.omega_chain` bit for bit. The issue's "the cached chain saves per k" was not true of `order8.py` (it prints 30 digits per k); this is the addition.

## Grids of record (declared before the runs of record)

Method B as in I282-rpi5's README: v = √l (R = e^{v²}), panels of width w on [0, V], N Chebyshev nodes per panel, cumulative integrals by the spectral integration matrix (`PanelB`, `PanelK`).

| name | N | w | V | working digits | panels | expected digits (empirical rate per node × N) | tail e^{−V²/2}V⁴⁰ | expected wall (setup in it) |
|---|---|---|---|---|---|---|---|---|
| G1 | 700 | 3/4 | 61 | 755 | 82 | 695 (0.993 N, `dev_09`) | 10⁻⁷³⁶·⁶ | 13 h (setup 4 h) |
| G2 | 590 | 1/2 | 62 | 750 | 124 | 697 (1.182 N, `dev_04`) | 10⁻⁷⁶³·⁰ | 12 h (setup 2.4 h) |

**Why these grids, and why they differ from the issue's N ≈ 450 and from #315's w = 1/4, 3/10.** The digits law N log₁₀(7.7/w) holds at wider panels (`dev_04`, `dev_05`: w = 1/2, 1 at N = 100; `dev_08`, `dev_09`: w = 1, 3/4 at N = 300, 330 digits, where Ω₀ … Ω₇ agree with their closed forms to 262.2 … 263.2 and 297.2 … 299.1 digits, the law 266.0 and 303.4: law-limited, not roundoff-limited, with 67 and 31 digits of working precision to spare),
so the choice is by cost. A k-step costs about P·N² (the pilot: 69 s at P·N² = 1.96e6, 200 digits; `dev_08`: about 112 s at 3.6e6, 330 digits) and the panel setup, an N × N inversion and product at working precision in pure Python (`PanelB.__init__`), about N³ (27 s at N = 120, 489 s at N = 300); at about 690 digits the sum is smallest near w = 1/2 … 3/4 (13 h projected for G1, 12 h for G2, against 13.5 h at w = 1/4 and 14 h at w = 1).
The projection is from the two tests and the pilot, scaled by P·N² and by (digits)^1.3 for the chain and N³ for the setup; **#315's projection was 1.7 times too low, so this one is an estimate**. The grids are meant to give about 690 digits, so that PSLQ runs at d = 640 (F bases with H = 10¹⁸ and X1 with H = 10¹⁶ fit; X2 and X3 hold heights up to 10¹² and 10¹⁰); the working precision is the expected digits plus 55 … 60.
Also run and reported, not gated: B1 (60, 2/5, 26, 100), B2 (100, 1/4, 32, 170), B3 (170, 1/4, 40, 285) (expected digits 77.1, 148.9, 253.1).
**The control grids** (`--cgrids`, used only for the controls of the grid-dependent mutations): C1 = (90, 1/4, 32, 160) (expected 134.0 digits), C2 = (85, 3/10, 31, 150) (119.8), named G1 and G2 in a `--cgrids` run, with the same bars (100 digits) as the grids of record.
The agreement of G1 and G2 on Ω₈ is an estimator range over grid and precision, **not a rigorous bound**; nothing here is a rigorous enclosure.
**What the evaluations share:** the table of c_m and h_k (one sympy expansion, E0, extended to k = 10), the analytic-at-throat condition, `PanelB`, `PanelK`, the cached chain and mpmath. G1 and G2 share the code and differ in N, w, V and precision.
#195's 64 values of W² (the full equation in a Rust crate, no matching) share none of the matched machinery and are the independent reference for Ω₈ (X6); the closed forms of Ω₀ … Ω₇ and #282's Ω₆, #315's Ω₇ are the planted truth.

## Criteria (each can fail; written before the runs of record)

"d digits" means a relative difference ≤ 10^−d. The code is `order10.py` at the commit named in "Results of record".

| id | statement | bar |
|---|---|---|
| E0 | the table of h_k (k = 0 … 10) and dY_k/dl (k = 1 … 10) equals the ε-expansion of the master equation | sympy residual 0 |
| CACHE | the cached chain equals the uncached chain on (24, 1/2, 12, 60 digits): Ω₀ … Ω₈ | relative difference ≤ 10⁻⁵⁵ |
| CKPT | the chain stopped after k = 6 and resumed from its checkpoint equals `order8.omega_chain` on the same grid: Ω₀ … Ω₈, slopes, residuals | bit for bit |
| LN2 | F = e^{4 ln 2 ε}(1 + Ω₀ε + … + Ω₅ε⁶) from the closed forms of Ω₀ … Ω₅: f₀ = 1, f₁ = 0 and d f_n/d ln 2 = 0 for n = 2 … 6 | sympy residual 0 |
| TR6 | Ω₆ as printed in omega6.md (24 terms) equals Ω₆ from the f₇ relation of #282 by exact algebra | difference 0 |
| LN2b | f₇ from the printed Ω₆ has d f₇/d ln 2 = 0 and equals the f₇ of #282's relation | sympy 0 |
| TR7 | Ω₇ as printed in omega7.md (37 terms) equals Ω₇ from the f₈ display of omega7.md by exact algebra | difference 0 |
| LN2c | f₈ from the printed Ω₇ has d f₈/d ln 2 = 0 and equals the f₈ display | sympy 0 |
| ZV1, ZV2, ZV2b | as in #315 (ζ(5,3) + ζ(3,5) = ζ(3)ζ(5) − ζ(8); the shuffle minus the stuffle; ζ(2,6) + ζ(6,2) = ζ(2)ζ(6) − ζ(8)), at 700 digits | residual ≤ 10⁻⁶⁹⁵ |
| ZV3 | ζ(5,3) against `mp.nsum` at 30 digits | 20 digits |
| ZV4 | PSLQ at 690 digits, H = 10¹²: no relation among π⁸, π²ζ(3)², ζ(3)ζ(5), ζ(5,3); a relation with nonzero ζ(6,2) and zero π²ζ(3)² coefficient among those four and ζ(6,2) | as stated |
| ZV5 | PSLQ at 690 digits, H = 10¹⁶ (budget 327 + 30 < 690): **no relation among the 20 ln 2-free constants of weight ≤ 9** | none |
| ZV6 | ζ(3), ζ(5), ζ(7), ζ(9) at 740 digits against Σ_{n ≤ 2000} n⁻ˢ plus order9.py's asymptotic tail (`hz`) | relative 10⁻⁶⁹⁵ |
| PL0 … PL5 | planted: Ω₀ … Ω₅ of G1 and G2 against their closed forms, the same code path that gives Ω₈ | 100 digits each (the issue's bar) |
| PL6 | planted: Ω₆ of G1 and G2 against #282's computed Ω₆ (its G1) | 100 digits |
| PL6c | Ω₆ of G1 and G2 against the identified closed form | 100 digits |
| PL7 | planted: Ω₇ of G1 and G2 against #315's computed Ω₇ (its G1, `inputs_I315_G1.json`; 593 digits) | 100 digits |
| PL7c | Ω₇ of G1 and G2 against its closed form (#315, #379; the f₈ display) | 100 digits |
| PLW | the control `wrong_Om_i` moves Ω_{i+1} of G1 and G2 (evaluated only under those mutations; the control's own statement) | change > 10⁻³ |
| SL | the evaluated slope of G_k in Ω_{k−2} against −4π, k = 2 … 10, G1 and G2 | 100 digits |
| RES | max over k = 2 … 10 of \|G_k at the root\|/\|slope\| | 10⁻¹⁰⁰ |
| M8 | Ω₈ of G1 against G2 (two grids, two precisions) | 100 digits (the issue's) |
| RNG | Ω₈ of G1 and G2 between −1.15e9 and −1.05e9 (#315's estimate −1.0938e9) | the range |
| X6 | Ω₈ of G1 and G2 against the polynomial extrapolation in 1/s of #195's 64 values of W² (qd, 60 digits, D = 50 … 10⁴) with Ω₀ … Ω₇ fixed at the closed forms: y = (W² − [s + Ω₀ + … + Ω₇/s⁷])s⁸ = Ω₈ + Ω₉/s + …, the K points of largest s, K = 14, 18, 22, 26, 30, 36, 44 | 1e-10 on every window (an estimator range, not a bound; set knowing 2.6e-15 … 7.8e-13 on a 177-digit Ω₈) |
| R9 | two-point extrapolation (s₂x₂ − s₁x₁)/(s₂ − s₁) of rem₉·s⁸ from D = 5103, 10⁴ against the computed Ω₈ | relative 1e-5 (an estimate; set knowing 5.7e-7) |
| R10 | the series through Ω₈ (of G2) against #195's W²: \|rem₁₀·s⁹(D = 10⁴) − rem₁₀·s⁹(D = 5103)\| (a wrong Ω₈ adds (error)·s) | 2.5e7 (set knowing 6.1e6) |
| TBL | the table of bases below equals the code's `PSLQ_BASES` | exact |
| PF1 … PF8, PF8m, PX1 … PX3 | PSLQ tool checks of the twelve bases below: the planted relation is recovered exactly and the perturbed basis on the planted target finds nothing | exact recovery; none |
| ID8 | Ω₈ from the relation PSLQ found in F8 (f₉ = −Σcᵢbᵢ/c₀, Ω₈ = f₉ − the exact ln 2 terms with Ω₇ from the f₈ display), evaluated at 760 digits, against G1 and G2 | 600 digits |
| ZL | F8 found a relation, and every relation found in a basis with ln 2 (X1, X2, X3) has zero coefficients on every ln 2 monomial | exact |

**ID8 and ZL are the structure's verdict and can fail**: if no relation of f₉ is found in the ln 2-free basis F8 they fail, and that is a result (*not found* in that basis), not a defect to repair.
Reported and not gated: the digits of G1, G2 against B1 … B3; Ω₈ to the working digits of every grid; rem₉·s⁸ and rem₁₀·s⁹ at the D of #195's list; each PSLQ verdict on the real f₉ (a relation not found is a result, not a failed check); Ω₈ by weight when a relation is found;
the coefficients of ζ(5,3) and ζ(9) in f₉ and the height of the integer vector.
**A failed check is a result to report, not something to repair by changing the check;** no criterion is loosened after data.

## PSLQ (declared before the run of record)

`mp.pslq(x, tol, maxcoeff = H, maxsteps = 4·10⁶)` on [f₉, constants…], f₉ computed from Ω₈ of G2 and the exact Ω₀ … Ω₇, rounded to d = min(640, ⌊digits G1 and G2 share on Ω₈⌋ − 32) digits, constants at d digits (ζ(5,3) by `order9.mzv2`, ZV1 … ZV4).
Tolerance τ = 10^−(d − 30) (the slack 30 as in #315). Budget (n + 1)·log₁₀(2H + 1) + 1, n = the number of constants. A relation counts only if (i) it holds at τ, (ii) **its budget plus the slack 30 is below d**, (iii) the basis with the first constant of non-zero coefficient shifted by √2·10⁻³ finds nothing,
(iv) the coefficient of f₉ is not zero, and (v) it holds at d + 20 digits (tolerance 10^−(d − 10)) on both G1 and G2. Otherwise "not found" or "found but does not count" is reported with the basis, d, τ and H.
**The bases (declared before any PSLQ of the real f₉).** The ln 2-free monomials of weight ≤ 9 (π²: 2, ζ(3): 3, ζ(5): 5, ζ(7): 7, ζ(9): 9, ζ(5,3): 8, products add): π⁶ζ(3), π⁴ζ(5), π²ζ(7), ζ(3)³, ζ(9) (weight 9), π⁸, π²ζ(3)², ζ(3)ζ(5), ζ(5,3) (8), π⁴ζ(3), π²ζ(5), ζ(7) (7), π⁶, ζ(3)² (6), π²ζ(3), ζ(5) (5), π⁴ (4), ζ(3) (3), π² (2), 1 (0): 20 constants.
They span the Euler sums of weight ≤ 9 (Zagier's dimensions 1, 0, 1, 1, 1, 2, 2, 3, 4, 5; independence is conjectural, ZV5 and ZV4 test it at H = 10¹⁶ and 10¹²). The bases with ln 2 are ln^j 2 times the ln 2-free monomials of weight ≤ 9 − j (ζ(5,3) enters at j = 0 and j = 1).
**XF (the full basis with ln 2, 71 constants) is not in this issue's acceptance** (#315's X1 … X3 are; XF is #441's) and is not run.
**The table below is the output of `order10.py table`; TBL compares it with the code, so that no H is typed from memory.**

<!-- table -->

| basis | constants besides f9 | n | H | budget | budget + slack |
|---|---|---|---|---|---|
| F1 | the 5 monomials of weight 9 | 5 | 1e18 | 110.8 | 140.8 |
| F2 | F1 and the 4 of weight 8 | 9 | 1e18 | 184.0 | 214.0 |
| F3 | F2 and the 3 of weight 7 | 12 | 1e18 | 238.9 | 268.9 |
| F4 | F3 and the 2 of weight 6 | 14 | 1e18 | 275.5 | 305.5 |
| F5 | F4 and the 2 of weight 5 | 16 | 1e18 | 312.1 | 342.1 |
| F6 | F5 and pi^4 | 17 | 1e18 | 330.4 | 360.4 |
| F7 | F6 and zeta(3) | 18 | 1e18 | 348.7 | 378.7 |
| F8 | F7 and pi^2, 1 (the ln 2-free basis, weight <= 9) | 20 | 1e18 | 385.3 | 415.3 |
| F8m | F8 without zeta(5,3) | 19 | 1e18 | 367.0 | 397.0 |
| X1 | F8 and ln 2 x the 15 monomials of weight <= 8 | 35 | 1e16 | 587.8 | 617.8 |
| X2 | X1 and ln^2 2 x the 11 of weight <= 7 | 46 | 1e12 | 579.1 | 609.1 |
| X3 | X2 and ln^3 2 x the 8 of weight <= 6 | 54 | 1e10 | 567.6 | 597.6 |

<!-- /table -->

(`n` is the number of constants besides f₉; a `PF`/`PX` line of a log prints n + 1, the length of the vector.)
The capacity of d = 640 digits fixes H: X1 holds heights up to 10¹⁶, X2 up to 10¹², X3 up to 10¹⁰; **#315's f₈ relation has height 2.93e10; the integer vector of f₂ … f₈ grew by 28, 49, 120, 10.6 per order, and the pure ζ(3) coefficients (−384, 3072, −36864, 565248, −10321920) by −8, −12, −15.3, −18.3,
so f₉'s height is expected at 10¹¹ … 10¹³ (a guess, not a result), above X3's H and near X2's.**
**What a relation's height does to a basis:** a basis whose H is below the height of the relation cannot find it, so its "not found" is for that H only; a basis with ln 2 can find the F8 relation only if H is above its height, and the check is then that the coefficients on the ln 2 monomials are zero.
**Run order and one rule, declared now:** F1 … F8, F8m (planted checks inside the real run, minutes); X1 after F8; X2, X3 are run on the real f₉ only if F8's relation has height below their H, else reported as "not run: height h above H" (its result would be the capacity caveat above, as in #315's `run_06c`);
**if F8 finds nothing, every basis is run** (X1 … X3 then are the only place a relation can be). **The planted-relation and perturbed-basis checks PX1, PX2, PX3 are made in any case, and are run during the grids** (`--no-real` on `dev_planted_f9.json`, at d = 640, which needs no grid data: the planted target is built from the true constants), as `run_06x_planted_Xn`;
the real runs of X1 … X3 then use `--no-planted`. The planted-check run at d = 640 stands for the real run's if the grids give d = 640; if they give less, the real run's d is smaller and its budget margin is larger.

**Planted truth** (the tool's size check): the same call on x = (Σ cᵢbᵢ)/den, cᵢ integers of 3 to 4 digits and den ∈ {3, 5, 7, 9, 11, 13, 15, 21, 45} drawn once with `random.Random(seed)` (seeds 440001 … 440007 for F1 … F7, 440008 for F8, 440012 for F8m, 440009, 440010, 440011 for X1, X2, X3),
bᵢ the true constants of the basis: the vector (den, −c₁ … −c_n) must be returned (up to sign), and the basis with b₂ + √2·10⁻³ must find nothing. (At the small d of a control run H is lowered to 10^max(4, ⌊(d − 35)/(n + 1)⌋ − 1).)
**What a result means.** If F8 finds a relation that counts, **F is free of ln 2 at ε⁹ and the relation is an *identification*** (PSLQ, at d digits, a *conjecture* until a by-hand reduction meets it; none is attempted); Ω₈ then follows by exact algebra (ID8).
If F8 finds nothing, the ln 2-free question has the answer *not found in F8* (at H = 10¹⁸, d = 640); X1 … X3 then say whether a relation with ln 2 exists in their span, and a relation found there with a nonzero coefficient on a ln 2 monomial is the answer *F has ln 2 at ε⁹*.
If F8 finds a relation and F8m does not, **ζ(5,3) enters f₉** (its coefficient is reported); if F8m finds the same relation, its ζ(5,3) coefficient is zero. A "not found" is for these bases only: odd powers of π, Catalan's constant, Li₄(½) and its products, Li₅(½) … Li₉(½) and the alternating sums of weight ≥ 6 beyond the ln 2 monomials are in no basis.

## Controls and what they break (targets are declared in amendments, after their development runs and before the controls of record)

Every check has a `--mutate=NAME` control. A control is **on target** when the set of checks that fire (FAIL) is exactly the declared set. Groups, each with its own nominal run:
(CHK) `sym struct cache ckpt`: `wrong_h`, `wrong_c6`, `wrong_c7`, `wrong_c8`, `wrong_c9`, `wrong_c10` (E0), `stale_cache` (CACHE), `stale_ckpt` (CKPT), `ln2_struct` (LN2, LN2b, TR6, …), `md_f8_coeff` (the ζ(5,3) coefficient of the f₈ display of omega7.md read one too high: TR7, LN2c);
(ZVC) `zv`: `zeta53_wrong` (ζ(5,3) · (1 + 10⁻³⁰)), `zeta9_wrong` (ζ(9) · (1 + 10⁻³⁰): ZV6), `zv5_wrong` (a constant replaced by a rational combination of two others: ZV5);
(T1) grid-dependent mutations on the control grids: `wrong_h`, `wrong_c6` … `wrong_c10`, `wrong_Om0` … `wrong_Om7`, `coarse_B`, `short_tail`, `stale_cache` (parts `evals values remainder`, and `pslq --bases=F1,F3 --no-real`, with H lowered because d is about 130 there);
(T2) post-processing mutations on the saved Ω's of record: `pslq_wrong_basis`, `pslq_wrong_target` (parts `values pslq remainder` with `--no-real --bases=F1,F3,F5 --pslq-cap=200`), `wrong_Om8_series` (Ω₈ + 10⁹ in R9, R10), `wrong_closed5` (Ω₅'s closed form + 10⁻³), `wrong_closed6`, `wrong_closed7`;
(T2b) the same two PSLQ mutations on F2, F4, F6, F8, F8m, X1, X2, X3 (`--pslq-cap=300`);
(ST) the structure verdict: `pslq --bases=F8 --pslq-cap=300 --save-rel=…` then `closed8 --rel=…` on the planted f₉ (`dev_planted_f9.json`) and on its relation: `ln2_leak` (f₉ + 1000 ln 2 ζ(3)ζ(5): F8 finds nothing, ID8 and ZL fire), `f9_rel` (a coefficient of the relation off by one: ID8), `ln2_zl` (a nonzero ln 2 coefficient put in: ZL), `zeta53_wrong`.

## Runs of record

| run | command (from `notes/wormhole_largeD`, `PY` = `~/Source/negative-mass-venv314/bin/python`, `STATE` = `~/Source/negative-mass-i440-state`, outside every repository) | expected |
|---|---|---|
| `run_01` | `$PY -I order10.py sym struct cache ckpt zv table --check=$RAW/README.md` | 16 checks (E0, CACHE, CKPT, LN2, TR6, LN2b, TR7, LN2c, ZV1 … ZV6, TBL), about 6 min |
| `run_02` | `$PY -I order10.py evals --grids=G1 --save=$RAW/G1.json --ckpt-dir=$STATE` (a transient user unit) | see the grid table |
| `run_03` | `$PY -I order10.py evals --grids=G2 --save=$RAW/G2.json --ckpt-dir=$STATE` (a transient user unit) | see the grid table |
| `run_04` | `$PY -I order10.py evals --grids=B1,B2,B3 --save=$RAW/B.json` | about 40 min |
| `run_05` | `$PY -I order10.py values remainder --load=$RAW/G1.json,$RAW/G2.json,$RAW/B.json --ref282=$RAW/inputs_I282_G1.json,$RAW/inputs_I282_G2.json --ref315=$RAW/inputs_I315_G1.json,$RAW/inputs_I315_G2.json --w2raw=$RAW/inputs_w2_growthD.txt` | PL0 … PL7c, SL, RES, M8, RNG, R9, R10, X6 |
| `run_06a` | `… pslq --bases=F1,F2,F3,F4,F5,F6,F7,F8,F8m --save-rel=$RAW/rel_a.json --load=$RAW/G1.json,$RAW/G2.json` | PSLQ at d = 640 |
| `run_06b` … `run_06d` | `… pslq --bases=X1 --no-planted --save-rel=rel_b.json`, X2 (`rel_c.json`), X3 (`rel_d.json`) | by the rule above |
| `run_06x_planted_X1` … `_X3` | `… pslq --bases=Xn --no-real --load=$RAW/dev_planted_f9.json` (during the grids) | PX1 … PX3 |
| `run_07` | `$PY -I order10.py closed8 --rel=rel_a.json,rel_b.json,rel_c.json,rel_d.json --load=…` | ID8, ZL, Ω₈ by weight |

(`$RAW` is `~/Source/negative-mass-raw/I440-dh610`.)
**Code of the runs of record `run_01` … `run_04`: `order10.py` at f05c491 of `wip/i440-omega8`** (`order9.py`, `order8.py`, `order4.py` unchanged from main at 09ac7ea). A later commit of `order10.py` is named, with its `git diff`, where it is used; the chain and the grids are not changed after the grids start.
**Stop condition:** a grid not finished in 30 h of wall time, or a PSLQ run not finished in 12 h, is stopped and reported with what finished (the checkpoint keeps the state). Memory is reported only; nothing is stopped for it. If G1 or G2 stops, the other grid and B1 … B3 are reported and PSLQ runs at the digits they share.
After a restart (`--resume`) the log says so. A grid that does not give the expected digits is reported, not rerun.

## Amendments

**A1 (2026-11-29, 05:37 PST, after the grids started and before any k-step of them was read; criteria unchanged):**
- **Started:** `run_02_evals_G1` and `run_03_evals_G2` at 05:34:30 PST (`launch_grid.sh`, units `nm-i440-G1`, `nm-i440-G2`, nice 10), load average 17.2 (`run_02_evals_G1.env`); `watch_grids.sh` logs one line per 30 minutes to `watch_grids.log`. `run_01` passed 16 of 16 first (code f05c491).
- **PX1's run of record is `dev_13_planted_pslq_F_X1`** (started 05:00, before this README existed): `pslq --no-real --bases=F1 … F8, F8m, X1` on `dev_planted_f9.json` at d = 640, whose PF1 … PF8m and PX1 are the same calls as `run_06a`'s planted checks and `run_06x_planted_X1`'s; the planted check reads no grid data. Its code is the working tree of 05:00 (the chain of e375d64; `--no-planted` was added to `check_pslq10` afterwards and does not change the planted path). `run_06x_planted_X1` is therefore not made.
- **PX3 was started now** (`launch_px.sh X3`, `run_06x_planted_X3`, unit `nm-i440-PX3`, 05:35) beside the grids, a fifth process of mine for a while, because it is the longest run of the issue: #315's X3 (n = 40, d = 560) took 109 minutes on the Mac for four PSLQ calls; the same scaling (n⁵, with n = 54 and d = 640) and this machine's factor 3 give about 21 hours for the two calls of PX3 (planted and perturbed) and about 10 hours for PX2 (n = 46); **a guess, within a factor 2**.
  **The stop condition of PX2 and PX3 is moved from 12 h to 36 h** (declared now, before their results); the other PSLQ runs keep 12 h. If PX3 is stopped, it is reported as not finished and X3's tool check is then not made.

**A2 (2026-11-29, 09:55 PST; before any grid result beyond the planted Ω₀, Ω₁ lines of the k = 2, 3 steps; no check, bar or mutation changed):** the targets of the controls, read from development runs on stand-ins that never touch the grids of record, and one regrouping.
- **Regrouping.** The development run `dev_23_t2_nominal` (control grids, which agree to 121.6 digits, so PSLQ at d = 89) **fired PF5** with no mutation: F5's budget 74.1 + slack 30 is above 89. That is the stand-in's digits, not the code; PF5 at d = 640 passes in `dev_13`. The record's T2 loads G1/G2 (d capped at 200), where F5 would fit, but a control must be the same job in development and in the record, so **T2 now runs `--bases=F1,F3` and F5 moves to T2b** (planted f₉, d = 300), whose bases are F2, F4, F5, F6, F8, F8m, X1 in development and **X1, X2, X3 in the record**. The first runs are kept (`dev_23_*`, `dev_24_*`, `dev_jobs_t2_v1.txt`, `dev_jobs_t2b_v1.txt`, `make_jobs_v1.py`); the new ones are `dev_26_t2_*` and `dev_27_t2b_*` (nominal: nothing fires).
- **Targets declared** (`declared_{chk,zvc,t1,t2,t2b,st}.json`, written by `declare.py` from the development logs; `ctl_summary.py PREFIX --declared FILE` compares). A control of record is **on target** when exactly this set fires and its nominal run fires nothing. **PX2 and PX3 in `declared_t2b.json` are predictions, not read from a development run** (X2, X3 at d = 300 were not run in development; the mutation acts on the basis the same way for X1): if they differ in the record, that is reported as off target.

| group | control | fires (declared target) | from |
|---|---|---|---|
| CHK | `ln2_struct` | LN2, TR6, LN2b, TR7, LN2c | `dev_20_chk` |
| CHK | `md_f8_coeff` | TR7, LN2c | `dev_20_chk` |
| CHK | `stale_cache` | CACHE, CKPT | `dev_20_chk` |
| CHK | `stale_ckpt` | CKPT | `dev_20_chk` |
| CHK | `wrong_c10` | E0 | `dev_20_chk` |
| CHK | `wrong_c6` | E0 | `dev_20_chk` |
| CHK | `wrong_c7` | E0 | `dev_20_chk` |
| CHK | `wrong_c8` | E0 | `dev_20_chk` |
| CHK | `wrong_c9` | E0 | `dev_20_chk` |
| CHK | `wrong_h` | E0 | `dev_20_chk` |
| ZVC | `zeta53_wrong` | ZV1, ZV2, ZV4 | `dev_21_zvc` |
| ZVC | `zeta9_wrong` | ZV6 | `dev_21_zvc` |
| ZVC | `zv5_wrong` | ZV5 | `dev_21_zvc` |
| T1 | `coarse_B` | PL0, PL1, PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, SL, M8, PF1, PF3, R9, R10, X6 | `dev_22_t1` |
| T1 | `short_tail` | PL0, PL1, PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, SL, RNG, R9, R10, X6 | `dev_22_t1` |
| T1 | `stale_cache` | PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, RES, RNG, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om0` | PL1, PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om1` | PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om2` | PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om3` | PL4, PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om4` | PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om5` | PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_Om6` | PL7, PL7c, X6 | `dev_22_t1` |
| T1 | `wrong_Om7` | X6 | `dev_22_t1` |
| T1 | `wrong_c10` | X6 | `dev_22_t1` |
| T1 | `wrong_c6` | PL4, PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_c7` | PL5, PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_c8` | PL6, PL6c, PL7, PL7c, R9, R10, X6 | `dev_22_t1` |
| T1 | `wrong_c9` | PL7, PL7c, X6 | `dev_22_t1` |
| T1 | `wrong_h` | PL0, PL1, PL2, PL3, PL4, PL5, PL6, PL6c, PL7, PL7c, RNG, R9, R10, X6 | `dev_22_t1` |
| T2 | `pslq_wrong_basis` | PF1, PF3 | `dev_26_t2` |
| T2 | `pslq_wrong_target` | PF1, PF3 | `dev_26_t2` |
| T2 | `wrong_Om8_series` | R9, R10 | `dev_26_t2` |
| T2 | `wrong_closed5` | PL5, PL6c, X6 | `dev_26_t2` |
| T2 | `wrong_closed6` | PL6c, X6 | `dev_26_t2` |
| T2 | `wrong_closed7` | PL7c, X6 | `dev_26_t2` |
| T2b | `pslq_wrong_basis` | PF2, PF4, PF5, PF6, PF8, PF8m, PX1, PX2, PX3 | `dev_27_t2b (+ PX2, PX3, predicted)` |
| T2b | `pslq_wrong_target` | PF2, PF4, PF5, PF6, PF8, PF8m, PX1, PX2, PX3 | `dev_27_t2b (+ PX2, PX3, predicted)` |
| ST | `f9_rel` | ID8 | `dev_25_st` |
| ST | `ln2_leak` | ID8, ZL | `dev_25_st` |
| ST | `ln2_zl` | ZL | `dev_25_st` |
| ST | `zeta53_wrong` | ID8, ZL | `dev_25_st` |

- **What the development runs show about sensitivity** (reported, nothing changed): `wrong_c10` (the sign of the l⁹/R term of c₁₀) moves Ω₈ by 0.0028 (2.6e−12 relative) on the control grids and `wrong_Om7` (Ω₇ fed into the chain wrong) by 0.028. **Only X6 (the #195 extrapolation, bar 1e−10, nominal differences 2.6e−15 … 7.8e−13) sees them in the grid controls**, and E0 sees `wrong_c10` symbolically; M8 (grid against grid), RNG, R9 and R10 cannot, and the PLk see nothing above their own order. M8 agrees with any error both grids share, so it is a check on the grids, not on the equations.
- **Timing so far:** PX3 (planted relation and perturbed basis in X3, n = 55, d = 640) **finished at 09:31, exit 0, PASS, 3 h 56 min** (relation recovered in 3906 s); my estimate of 21 h was 5× high. G2's panel setup ended at about 07:23 (1 h 50 min), then k = 2 took 2641 s and k = 3 took 4129 s; G1's k = 2 took 3249 s. The stop condition is unchanged.

**A3 (2026-11-29, 15:25 PST; no grid result of record read; no check, bar, mutation or target changed):** controls of record so far, and one failed launch.
- **On target** (`ctl_summary.py ctl_GROUP --declared declared_GROUP.json`): CHK 11 of 11 (`ctl_chk_*`), ZVC 4 of 4, ST 5 of 5, T1 18 of 18 (`ctl_t1_*`, started 11:16, finished before 15:16), each nominal firing nothing. Every control fired exactly its declared set.
- **T2b of record did not run.** Its jobs (`make_jobs.py`) load `G1.json,G2.json` to take d from the grids' agreement (capped at 300), and those files do not exist until the grids finish; the three jobs died at the load (`FileNotFoundError`, no PSLQ ran; kept as `failed_noG1_ctl_t2b_*`). They, and T2 (`ctl_jobs_t2.txt`), run after G1 and G2 finish; the declared sets are unchanged.
- **Grids** (steps in s, k = 2 …): G1 3249, 3731, 3411, 4290, 3851, 3049 (through k = 7 at 14:35); G2 2641, 4129, 3505, 3900, 4613, 3777, 3389 (through k = 8 at 14:36). The steps are roughly constant, not growing; ETA G2 about 17:00 and G1 about 18:00 PST.

**A4 (2026-11-29, 19:07 PST; after run_05, run_06a, run_06b and run_07 were read, before the control below ran; no check, bar, mutation or target changed):** a check without a control gets one.
- Counting the checks of the runs of record against the declared targets (`declared_*.json`) shows four that no control fires: ZV2b, ZV3 (the one ζ(5,3) mutation does not reach them), TBL (no mutation of the README was made) and **PF7**: F7 is in neither T2 (F1, F3) nor T2b (F2, F4, F5, F6, F8, F8m, X1, X2, X3), and F7 is the basis where the relation is first found.
- **T2c** (`ctl_jobs_t2c.txt`, `declared_t2c.json`): `pslq --no-real --bases=F7 --pslq-cap=300 --load=$RAW/G1.json,$RAW/G2.json` with `pslq_wrong_basis` and `pslq_wrong_target`, and the nominal run. **Declared target (a prediction by analogy with PF1 … PF8m, not read from a development run): each mutation fires PF7 alone; the nominal run fires nothing.** If it differs it is reported as off target. ZV2b, ZV3 and TBL stay without a control and are reported as such.

**A5 (2026-11-29, 19:13 PST; after run_07 was read; no criterion changed):** one extra check, not a declared one. `indep_eval_om8.py` (log `indep_eval_om8.log`, exit 0) evaluates the printed Ω₈ of `run_07_closed8.log` at 55 digits with code that shares only mpmath with `order10.py` (the expression parsed by sympy, ζ(5,3) = Σ n⁻⁵(ζ(3) − ζ(3, n)) by `nsum`, `order9.mzv2` not used): relative difference from Ω₈ of G1 and of G2 7.0e−55, the script's precision. It adds nothing to ID8's 685 digits; it checks the convention of ζ(5,3) and the evaluation code of `run_07` independently.

## Results of record (written after the runs; the criteria above and the amendments are unchanged)

**Code:** `order10.py` at **f05c491** of `wip/i440-omega8` for every run of record (and for the controls); **4f14c71** (same branch) adds `omega8.md`, `order10_output.txt` and `order10_graph.svg` and leaves `order10.py` unchanged. `order9.py`, `order8.py`, `order4.py` are main's at 09ac7ea. The note is `notes/wormhole_largeD/omega8.md`; `order10_output.txt` there concatenates the runs of record and the control summaries (`assemble_output.py`). Every number below is in a log of this folder.

| run | exit | wall | peak RSS (kB, reported only) | started (UTC) | checks |
|---|---|---|---|---|---|
| `run_01_sym_struct_cache_ckpt_zv_table` | 0 | 3:43.16 | 71644 | 2026-11-29T13:30:17Z | 16 pass, 0 fail |
| `run_02_evals_G1` | 0 | 12:07:14 | 2024800 | 2026-11-29T13:34:32Z | 0 pass, 0 fail |
| `run_03_evals_G2` | 0 | 11:23:55 | 2389236 | 2026-11-29T13:34:32Z | 0 pass, 0 fail |
| `run_04_evals_B` | 0 | 31:50.22 | 567352 | 2026-11-29T17:55:13Z | 0 pass, 0 fail |
| `run_05_values_remainder` | 0 | 0:05.96 | 62628 | 2026-11-30T01:43:35Z | 17 pass, 0 fail |
| `run_06a_pslq_F` | 0 | 24:49.37 | 63232 | 2026-11-30T01:44:23Z | 9 pass, 0 fail |
| `run_06b_pslq_X1` | 0 | 52:54.23 | 64152 | 2026-11-30T02:09:54Z | 0 pass, 0 fail |
| `dev_13_planted_pslq_F_X1` | 0 | 49:02.47 | 64456 | 2026-11-29T13:01:28Z | 10 pass, 0 fail |
| `run_06x_planted_X2` | 0 | 2:11:21 | 66272 | 2026-11-29T17:02:55Z | 1 pass, 0 fail |
| `run_06x_planted_X3` | 0 | 3:56:03 | 67468 | 2026-11-29T13:35:33Z | 1 pass, 0 fail |
| `run_07_closed8` | 0 | 0:05.16 | 62688 | 2026-11-30T03:03:04Z | 2 pass, 0 fail |

(`dev_13` is PX1's record; its PF lines repeat run_06a's and are counted once.) `run_06c` and `run_06d` (X2, X3 on the real f₉) were **not run**, by the rule of the PSLQ section: the height of F8's relation, 1.08e13, is above X2's H (10¹²) and X3's H (10¹⁰).

**Answer.**

- **Ω₈ = −1093831752.38593349484964067934595986734394789895935242676329126589783673429118041384765…** (G1). G2 agrees to **685.1 digits** (bar 100). Ω₀ … Ω₇ planted: G1 690.2 … 691.1 digits, G2 684.3 … 685.3 (bar 100; the README expected about 695 and 697, so both grids are 4 to 12 digits low: reported, not rerun). B1 … B3 give 77.8, 148.9 and 250.9 digits of Ω₈ against G1.
- **#195's W² (X6, the independent check):** the refit with Ω₀ … Ω₇ planted gives Ω₈ to 2.6e-15 … 7.8e-13 in absolute difference over windows K = 14 … 44 (bar 1e-10). R9 5.71e-7 (bar 1e-5), R10 6.12e6 (bar 2.5e7).
- **f₉ is found by PSLQ at d = 640 in the ln 2-free basis of weight ≤ 9 (F7, F8) and again in X1 (ln 2 to the first power; the same relation, zero on every ln 2 monomial):** 18 monomials of weights 9 … 3, none of π², 1; height 1.08e13 = 2¹⁴·3³·5³·7²·3989; the coefficient of ζ(5,3) is −34045952/5, of the new ζ(9) −2057216, of the pure ζ(3) 215875584. F8m (F8 without ζ(5,3)) finds nothing: ζ(5,3) stays. Closed form of Ω₈ (55 terms, weights 9 … 3): `run_07_closed8.log`; it equals G1 and G2 to 685 digits (ID8), and a second evaluation (A5, 55 digits) agrees to 7.01e-55.

| basis | constants besides f₉ | n | H | budget | result |
|---|---|---|---|---|---|
| F1 | the 5 monomials of weight 9 | 5 | 1e18 | 110.8 | not found |
| F2 | F1 and the 4 of weight 8 | 9 | 1e18 | 184.0 | not found |
| F3 | F2 and the 3 of weight 7 | 12 | 1e18 | 238.9 | not found |
| F4 | F3 and the 2 of weight 6 | 14 | 1e18 | 275.5 | not found |
| F5 | F4 and the 2 of weight 5 | 16 | 1e18 | 312.1 | not found |
| F6 | F5 and π⁴ | 17 | 1e18 | 330.4 | not found |
| F7 | F6 and ζ(3) | 18 | 1e18 | 348.7 | **found** |
| F8 | F7 and π², 1 (the ln 2-free basis, weight ≤ 9) | 20 | 1e18 | 385.3 | **found**, the same relation, zero on π², 1 |
| F8m | F8 without ζ(5,3) | 19 | 1e18 | 367.0 | **not found**: ζ(5,3) stays in f₉ |
| X1 | F8 and ln 2 × the 15 monomials of weight ≤ 8 | 35 | 1e16 | 587.8 | **found**, the same relation, zero on the 15 ln 2 monomials |
| X2 | X1 and ln²2 × the 11 of weight ≤ 7 | 46 | 1e12 | 579.1 | **real run not made** (height 1.08e13 above H); planted check PX2 passes |
| X3 | X2 and ln³2 × the 8 of weight ≤ 6 | 54 | 1e10 | 567.6 | **real run not made** (height above H); planted check PX3 passes |

**Checks of the runs of record: 56 PASS, 0 FAIL of 56 (47 distinct; `dev_13`'s repeated lines counted).**

**Controls of record: 51 runs, 50 on target.** T1 18/18, CHK 11/11, T2 7/7, T2c 3/3, ST 5/5, ZVC 4/4, **T2b 2/3: the nominal run fires PX3 (declared silent), off target.** At d = 300 (n = 55, H = 10⁴, den 13, seed 440011) PSLQ did not recover the planted relation of X3 in 2194 s although the declared budget (237.6 + 30) is below 300; PX2 (n = 47, budget 203.1) recovered at d = 300 in 967 s, PX3 at d = 640 in 3906 s. The cause is not established; the criterion was not changed. The two T2b mutated controls fire the other eight checks of the group (silent in the nominal run) and PX3, which fired for another reason, so they do not show that PX3 fires for a wrong basis or target. **43 of the 47 checks have a demonstrated firing control; ZV2b, ZV3, TBL have no mutation that fires them, PX3's control is off target.** 32 distinct mutations. `python3 ctl_summary.py ctl_<group> --declared declared_<group>.json` prints each comparison.

**Disclosures and discrepancies.**

- `run_02_evals_G1.env` and the other `.env` files say "cores 1": `nproc` honors `OMP_NUM_THREADS=1`; the machine has 20 threads, shared with choptuik-large-d (load average 17 to 20), runs at nice 10.
- Five processes of mine ran at the start (A1); later never above four.
- Projections: the grids 13 h and 12 h (actual 12 h 07 m and 11 h 24 m, 7 and 5 % high), PX3 21 h (actual 3 h 56 m, 5 times high).
- The T2b controls of record first died at launch (no `G1.json` yet; logs `failed_noG1_ctl_t2b_*`) and were rerun after the grids (A3). The `ctl_t2b_*.log` committed earlier (0bfd364c) are partial copies of the reruns taken while they ran; the files now hold the complete logs.
- README.md (Paper III summary) says "F free of ln 2" with no order or status; `notes/wormhole_largeD/README.md` lines 87 and 202 still call Ω₇ an estimate and say F is free through ε⁷. Not edited (proposed text in omega8.md).
- XF (71 constants) is #441's.
