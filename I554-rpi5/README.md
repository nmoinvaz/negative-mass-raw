# I554-rpi5: real-frequency scattering of l = 3 gravitational waves off the compact star: widths, delay signs, the sign of g (declarations, runs, logs)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one BLAS thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/554 (tests H of #553; follows #551, #552).
Code: branch `wip/i554-realaxis`, files `phase2/nonradial/realaxis554_*.py` (est, pl, star, run, summary). Everything is **numerical evidence**.

This section was written before any run of record. Runs before it (a few S evaluations to see that the code works: off-resonance convergence, a scan of
the stored c04 zero at 1.30) are development, not of record, and are not quoted as results. Nothing below is changed after a run of record.

## What is measured

Time dependence e^{i sigma t}, s = i sigma, sigma real and below 1 - omega, so both scalar components (frequencies omega -+ sigma) decay and only the
l = 3 polar wave is open. S(sigma) = A_out / A_in is the Zerilli reflection amplitude of the star (|S| = 1). A pole p = sigma0 + i eta of S is the
complex frequency s = i p of a zero of the determinant, so eta = -Re s. eta > 0 decays and has a positive Wigner delay tau = -d arg S / d sigma;
eta < 0 grows and has a negative delay. This is the same exterior condition as #501's and #6's, so the pole of S is the zero of their determinants.
The width Gamma/2 is |eta|. The code never forms their determinants.

## Independence record

Shared with #6 and #501 (unchanged imports): the stored background snapshots through `indep_polar501_bg.py` (SnapBG, `tail_coef`) and the
perturbation matrix T and constraint vector c from `indep_polar501_coef.py`. A coefficient error in T would be common to all three codes; it is not tested here.
Not imported: `polar_solver.py`, either determinant, `indep_polar501.py` (Newton solver, Zerilli exterior), any root finder of #6 or #501.
New here: the Zerilli exterior (asymptotic series in 1/r, then inward Gauss-Legendre propagation; its Wronskian f(Zc Zs' - Zs Zc') = sigma and its
agreement with T in vacuum are checked), shooting from the origin (leading Frobenius matrix at r00 = 2e-3) with per-panel QR, matching by the null
vector of the 7 x 7 matrix, S, the estimators. Exterior of the stars is Schwarzschild with the snapshot's Mext (negative, -6.50 at alpha_0 = 1.30).

## Estimators

E1 pole fit. Model S(sigma) = exp(i phi(sigma)) (sigma - conj p) / (sigma - p), phi a real polynomial of degree d in (sigma - sigma_ref).
Free: sigma0, eta (either sign), the d + 1 coefficients. Complex least squares of S - model over the samples, started at eta = +-|eta_guess| and
the lower cost kept. Start values come from a variable-projection fit (S ~ polynomial of degree d + 1 + C / (sigma - p), linear in the polynomial and C, p scanned
from sigma0 offsets 0, +-1e-9 ... +-1e-4 and both signs of eta). Samples: center +- u, u log-spaced, 8 per decade, from u_lo = max(0.5 |eta_guess|, 1e-9) to
300 w, w = max(|eta_guess|, 1e-6). The center is moved to the fitted sigma0 and S is sampled again until |change of sigma0| < 0.1 u_lo (at most 4 rounds).
E1.3 fit ensemble: d in {1, 2, 3}, u_max in {30, 100, 300} w, u_min in {0.5, 3, 10} |eta_prelim| (never below 1e-9), where w = max(|eta_prelim|, 1e-6) and
eta_prelim is the (d = 2, u_max = 100 w, u_min = u_lo) fit of the localization. Reported value = median over the ensemble; **fit spread** = half the range. The spread is a spread over fit
choices, not a confidence interval and not a rigorous enclosure.
E2 direct delay. tau(sigma) = -arg[S(sigma+h)/S(sigma-h)] / (2h), h = 0.1 u. Pole part = mean of tau at sigma0 +- u1 minus mean at sigma0 +- u_far,
u1 = max(1e-9, 10 |eta|), u_far = 30 w. Its sign is the delay sign. Valid when |pole part| exceeds 10 times |tau(sigma0 + u_far) - tau(sigma0 - u_far)|.
E3 residue and signed coupling. F(sigma) = a_ref(sigma) / A_in(sigma) (a-component of the scattering solution at r_ref, A_in = 1); linear least squares
of F = R / (sigma - p) + b0 + b1 (sigma - sigma0) with p from the central E1 fit (d = 2, u_max = 100 w), over u_lo <= |u| <= 100 w. Then g_op = Re[R exp(-i phi(sigma0)/2) i^k], k in {0..3} fixed
once per family at the first member as the value minimising |Im|/|Re| and frozen. phi(sigma0) is unwrapped continuously along the family; a jump of
more than 1.5 rad between consecutive members is reported as ambiguous and the sign of g there is not claimed. The check |Im g_op| / |g_op| < 0.1 must hold
at every member, else g is undetermined there. g has an arbitrary global sign; only relative signs along the family are used. The profile cross-check
repeats E3 at three more radii and the b component; the relative sign along the family must agree for all of them.

## Leading-order error

The width read from the real axis is eta of a one-pole model. The terms it drops are (i) variation of the background beyond degree d across the
window, (ii) neighbor poles and cuts of S, (iii) noise of S (about 5e-10 off resonance from the r_m, rfar, mesh and Gauss-order variations, see dev/).
Their size is estimated per resonance by the fit spread of E1.3 and on the planted models by the same ensemble. The Wigner peak-delay bias
(about gamma |tau_bg|) does not enter, since the pole position and not the peak is fitted. Energy-balance (H's Re s = L_GW / (2|E|)) is not tested here, only
that the pole's imaginary part equals the stored Re s.

## Bars (fixed now)

PL (first). Planted mass-spring string end, rate eta = eps T / (2 m) exactly (m = 2e8, K = 5e7, T = 1: |eta| = 2.5e-9 at sigma0 = 0.5), eps = +1 (positive
energy, decays) and eps = -1 (negative energy, grows); variants: clean; noise 2e-10 (complex, rms); background phase 0.7 + 3u - 40 u^2; a neighbor resonance
of opposite sign at u = +2e-3 with |eta| = 5e-5. Pass: |eta_est / eta - 1| <= 0.01, sign(eta_est) = eps, E2 sign = eps, for all 8 cases.
PL sign of g (touch family). Wall at x = 0, oscillator at x = d, coupling lambda; exact pole by Newton; g_exact proportional to lambda sin(Omega d);
members Omega d / pi = 0.97, 0.99, 1.01, 1.03. Pass: classifier says TOUCH (g changes sign between consecutive members, sign(eta) the same at all members
and equal to eps); g_op / g_exact is one constant within 2% across the members; eta_est within 1% of the exact pole at every member whose |eta| > 1e-10.
Control family: Omega d / pi = 0.80, 0.84, 0.88, 0.92 (no zero of g): classifier must say NO SIGN CHANGE. The same for eps = -1.
W (alpha_0 = 1.30). For each of the four stored zeros: sign(eta_est) < 0 and E2 sign < 0; |(-eta_est) - Re s_stored| <= max(0.02 Re s_stored, 3 spread),
spread the fit spread. Stored: c01 4.180437873229e-05, c02 1.360887385538e-06, c03 3.053872822979e-08, c04 2.424469434673e-09 (#550 / #548, L = 50).
sigma0 versus the stored Im s is reported, no bar (the backgrounds differ at 1e-9).
Numerical checks of the S code: vacuum map vs T on the three wave components below 1e-9; Wronskian = sigma within 1e-9; S changes by less than 1e-8 under
r_m (20, 28, 44), rfar (80, 150), Gauss order (6, 10), mesh halving, r00 (1e-3, 5e-3); the real structure of T (max|Im T| / max|Re T| < 1e-12).
T (c03 at 1.1750, 1.1781, 1.1812, 1.1875; the upper zero at 1.0875, 1.0750, 1.0688, then 1.0781, 1.0719 if time remains). Per star: eta_est, spread, E2 sign,
g_op with its check. Outcomes, decided only from members where |eta| > 3 spread and the g check holds:
 O1 TOUCH: g changes sign between consecutive members and the delay sign is the same at all members. Supports P3 (#553).
 O2 NO SIGN CHANGE: g keeps its sign and the delay sign is the same: no zero of g among the members; P3 is not supported there.
 O3 CROSSING: the delay sign changes between members: falsifies P3, and falsifies H if Im s < 1 - omega at both.
 O4 UNDECIDED: any member fails the |eta| or g check, or phi is ambiguous.
Below 1 - omega: every Im s is checked to be below 1 - omega (0.5672 at 1.30; the snapshots give the others).

## Mutations (each must make its check fail; `--mutate=NAME`)

PL: `conj` (S -> conj S: both signs flip), `rate2` (planted S with half the rate, claimed rate unchanged), `noise` (complex noise rms 0.2), `branch` (phi taken
mod 2 pi, no unwrapping along the family: the sign of g flips where phi crosses the cut), `window` (u_max = 3e-2 for all, so the polynomial cannot follow the neighbor and the background).
Star: `moncrief` (3 -> 2 in the wave map: vacuum check), `ell` (wrong l(l+1): vacuum check and W), `qsign` (Q -> -Q), `omega` (1.01 omega), `kappa` (scalar
Robin sign), `swap` (cs -> -cs: delay sign), `bgshift` (u + 1e-3 beyond r_m: r_m independence).
Fire = the check's bar is violated. A mutation that does not fire its check is reported.

## Plan and cost

1. PL (seconds). 2. S code checks. 3. W: four resonances, about 200 S evaluations each (about 0.1 s each at rm = 34). 4. T: 7 stars. 5. mutations on c04.
Cap 10 h compute; the S evaluation is cheap, so the cost is expected to be minutes, not hours.

## Amendments (2026-12-05, written before the W and T runs of record were read)

1. **PL `window` missed.** The declared mutation (u_max = 3e-2 for all fits) did not violate the 1 % bar: the worst rate error was 3.2e-4 (neighbor case,
   `runs/pl_window.json`, `logs/pl_window.log`, first batch, no spread gate). A development scan (u_max 0.3, 1, 3; not kept) stayed below 1 % as well
   (worst 8.6e-3 at u_max = 1, bgphase): the planted models lie in the estimator's model class except for the neighbor. At u_max = 3 the bgphase fit spread
   is 2e8 times eta, so the rule already used for W and T (|eta| > 3 spread) fires. Amendment: that gate is also applied to the 8 PL1 cases, and the
   mutation `window3` (u_max = 3 for all fits) is added. `window` stays declared and is reported as MISSED. The first batch (`pl_*`) is kept; the
   batch with the gate is `pl_v2_*`. The first batch also had a bug in `scripts/run_pl.sh`: its `.rc` file always held 0 (the exit codes are in the logs).
2. **Numerical variants.** Every star is rerun under the ten variants of `realaxis554_check.py` (r_m 20, 28, 44; r_far 80, 150; Gauss order 6, 10; mesh
   halving; r00 1e-3, 5e-3), `--variant=NAME`. The outcome of record is the default run. An outcome is called robust when it is the same under every
   variant. The half-range of eta over the variants is reported as the *variant spread*, a separate and larger error estimate than the E1.3 fit spread.
3. **Star mutations through W.** On c04 at 1.30, `--mutate=` qsign, omega, kappa, swap, ell, moncrief, noreal, outgoing, bgshift. Fire = the W bar fails
   or the fit fails (a failed fit is recorded, not hidden). `outgoing` (Zerilli series with s -> -s: Wronskian sign flips) is new.
4. **Development before the runs of record.** The estimators were run on c04 at 1.30 and on the four c03 stars (unrecorded scratch runs) to see that the
   code ran; no bar, window or ensemble choice was changed after them.
5. **S-code checks** (`logs/check_*.log`): all bars met unmutated; moncrief, ell, noreal, outgoing and bgshift each fired.

## Results (2026-12-05)

Code: `wip/i554-realaxis` eccfd49 (note `phase2/nonradial/realaxis554.md`, numbers `realaxis554_output.txt` produced by `realaxis554_output.sh`).
Status: numerical evidence. The summaries are `runs/summary_W.json`, `runs/summary_T_c03.json`, `runs/summary_T_up.json`.

| item | verdict |
|---|---|
| PL (planted rate and sign) | PASS: 8 of 8 PL1 cases within 4.4e-10 of the exact rate with the right sign; PL2 touch O1 and control O2 for both signs of eps |
| W (four widths at 1.30) | PASS: all four, largest difference to the stored Re s 7.8e-6 (c04), bar 2 %; delay sign -1, below 1 - omega |
| T c03 (1.1750, 1.1781, 1.1812, 1.1875) | O1 TOUCH, five references and ten variants; delay -1 and valid at all four stars; g changes sign between 1.1781 and 1.1812 |
| T upper zero (1.0875, 1.0750, 1.0688) | O1 TOUCH, same; delay -1 and valid at all three; g changes sign between 1.0750 and 1.0875 |

g = 0 is interpolated, not seen: c03 1.18089 (linear on the pair), 1.18088 (polynomial through all four); upper zero 1.07745 (linear),
1.07666 (quadratic through all three). No star lies there. H is not falsified (no delay-sign change at any of the 7 stars). P3's claim that the
minimum of Re s is exactly 0 is untested.

Mutations: PL conj, rate2, noise, branch, window3 FIRED, **window MISSED**. S-code checks: moncrief, ell, noreal, outgoing, bgshift FIRED, **kappa MISSED**.
W on c04: qsign, omega, swap, ell, noreal, outgoing, bgshift FIRED; **kappa MISSED** (eta unchanged to 7.8e-6 relative), **moncrief MISSED** at W
(eta moves 0.9 %, inside the 2 % bar; it fires at the S-code vacuum check, as declared in Amendment 5).

Not run: the stars 1.0781 and 1.0719 of the upper zero. There are no snapshots for them and their zeros would need a root finder, which is
forbidden here (#552's chain has no star at those alphas).

Disclosure of development runs after the runs of record: `dev/kappa_relax.py`, `dev/kappa_relax.log`. It tests why `kappa` is missed: |S_kappa - S| at the
c04 pole is 2.2e-9 at r_far = 110, 3.8e-3 at 40, 0.74 at 30 and 1.8e-3 at 24 (rm = 20). The first attempt crashed (r_far below rm = 34, a negative mesh
count) and was rerun with rm = 20. So the mutation acts, and is below every bar at r_far = 110. No bar, window or choice of the runs of record was changed.

Offsets reported with no bar: sigma0 of the S-pole minus the stored Im s is 1.4e-10 or smaller at 1.30, and -0.5e-9 to -7.1e-9 on the T stars.
The ratio -eta/g^2 is 0.348 to 0.390 on c03 and 0.304 to 0.445 on the upper zero (the scale of g is relative).

Compute: 100 star runs, 0.60 h (sum of `sec` in `runs/res_*.json`), plus the PL runs, the S-code checks and the summaries (minutes). Cap was 10 h.
Pairs of processes at nice 10, one thread each, load below 4.
