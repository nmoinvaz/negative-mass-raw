# I488-mac: independent review of #418's hand step for Theorem E (k1, k', k'', the contraction, the eight eta1): checks, bars, mutations, logs

Machine: the coordinator's Mac (Apple M5, 32 GB, shared), task agent negative-mass-mac-i488-me.
Issue: https://github.com/nmoinvaz/negative-mass/issues/488 (review of #418's hand step; #484 has its own folder, I484-mac).
Code: `notes/warp/conical_review_constants.py` on branch `wip/i488-review-constants` of negative-mass (worktree
`~/Source/negative-mass-i488`), run as `python -I` with `~/Source/negative-mass/.venv/bin/python` (3.14.7, mpmath 1.3.0, sympy
1.14.0, numpy 2.5.4, scipy 1.18.1). The note is `notes/warp/conical_review_constants.md` §1 (the hand derivation, committed
1539327 before the code existed and before `conical_params_constants.py` was opened).
This README was written after the development runs and before the run of record, with the script frozen at

    sha256 908f2635a808fd9e402af8e3fbcefdd45fb565aa284ca8bbf734fd63fed9f3a4  conical_review_constants.py

Commits on `wip/i488-review-constants`: 1539327 (note §1, hand derivation), ddc1311 (script), 109d68e (note §2–§4). Run of record
stamp 20261129T101540 (script sha256 above, unchanged since the hash was taken); results: 12 of 12 checks pass, all 10
mutations fire the declared checks (exit 0 both).

## What the folder holds

    README.md   this file: checks, bars, mutations, planted truth, what is shared, development record
    logs/       main_<stamp>.log (all checks), controls_<stamp>.log (nominal, then each mutation); never overwritten

## What is shared with #418, and what is not

Taken as given (statements in the notes, not re-proved): formula (1); Lemma 3's fixed-point form of the huge root; Theorem A
(a), (c), (e); the certified k_zeta(g_hi) <= 16 + 1.01 g_hi and k_g <= 237/50; the eight (F_inf, C, eta_R). The #418 eta1 list was
read before the recomputation (not blind). `conical_params_constants.py` was not opened for the run of record; the script imports
nothing from it, from `conical_params.py` or from `conical_attraction.py`. Its interval arithmetic is `mpmath.iv` (not #418's
fixed-point class), its root is Newton on Lemma 3 (float64 and mp), cross-checked against `mp.polyroots` of P from
`conical_attraction.md` §1.

## Checks, bars, mutations (each can fail)

Status of a check: *certified* (interval enclosures with mpmath.iv, trusted code `mpmath.iv`), *exact* (sympy), *planted* (a
function whose supremum or answer is known in closed form, through the same code path), *numerical evidence* (sampled).

| check | what | bar (written before the run of record) | status |
|---|---|---|---|
| `eps_form` | eps(t) = k' sigma (2t+3)/4 + k'' sigma^2/16 from its two integrals | sympy: int_t^inf e^{-2s}(1+s) ds = e^{-2t}(2t+3)/4 and int_t^inf e^{-4s} ds = e^{-4t}/4 differences are 0; `mp.quad` rel diff < 1e-30 at 4 (t, k', k'') | exact + quad |
| `eps_deriv` | d/dt[sigma (2t+3)] = -4 sigma (t+1); eps decreasing | sympy residual 0; eps strictly decreasing at 400 t in [ln eta_R, ln eta_R + 40] for each of the eight cases | exact + grid |
| `k1_plant` | k1 is the exact sup of Theorem A (c)'s ratio: zeta = 1.14 (1/4 + 50 ubar tau) e^{-2 tau}; planted at (eta0 = 32, g = 1e-6: first term dominates) and (eta0 = 1000, g = 1e5: second dominates) | sup over t >= ln eta0 of 1.14 eta0^2 (1/4 + 50 ubar tau)/(k1 (1+t)) in [1 - 1e-6, 1 + 1e-12] in both | planted |
| `kp_plant` | k' = k_zeta (1 + k1): k_zeta (1 + k1 (1+t))/(k' (1+t)) <= 1 for t >= 0, equality at t = 0 | sup over t in [0, 200] in [1 - 1e-12, 1 + 1e-12] for each of the eight cases (code's k') | planted |
| `kpp_plant` | k'' = 2 g_hi k_g: planted g1 = g_hi, g2 = g_hi e^{-2 lam}; k_g |g1 - g2|/(k'' lam) <= 1, equality as lam -> 0 | sup over lam in [1e-12, 3] in [1 - 1e-9, 1 + 1e-12] for each of the eight cases | planted |
| `eta1_plant` | eta1 search on constants with a known threshold: (k'' = 0, k' = 2 h^2/(2 ln h + 3)), (k' = 0, k'' = 8 h^4), h = N - 1/2, N in {7, 100, 12345, 10^6}; two mixed pairs (k', k'') = (5, 100), (3e4, 2e9) with t* by bisection at 50 digits | eta1 = N exactly (resp. ceil(e^{t*})); eps(eta1) <= 1/2 < eps(eta1 - 1) as enclosures | planted |
| `eta1_eight` | the eight eta1 from the reviewer's k1, k', k'' (declared k_zeta = 16 + 1.01 g_hi, k_g = 237/50, eta0 = eta_R, g_hi = F_inf^2) with mpmath.iv | equal to #418's 79, 137, 114, 323, 3596, 474767, 9526, 2936833; eps(eta1).hi <= 1/2 < eps(eta1 - 1).lo; eps(eta_R).lo > 1/2 | certified (given the constants) |
| `lower_hand` | hand lower bounds k_zeta(g_hi) >= 15 + g_hi, k_g >= 9/2 (note §1.7): f_zeta/sigma at zeta = 0, f_g/sigma at zeta = 1/2, central differences, mp 50 digits, real f and planted f; declared constants above them | real within 1e-6 (1+g) of 15+g at g in {0.001, 1, 100, 16384} (sigma = 1e-9/(1+g)^2) and 1e-5 of 9/2 (sigma = 1e-9, g = 3); planted within 1e-10 (1+g), 1e-10; declared >= both | planted + numerical |
| `root_xcheck` | Newton on Lemma 3's Phi against `mp.polyroots` of P(w) (huge root, e = 1 + 2 a w) at 150 random (sigma, g, zeta) | mp (60 digits) difference <= 1e-20; float64 relative <= 1e-9 | numerical evidence |
| `lip_plant` | the Lipschitz inequality (R3)+(R4) pointwise for the planted f (Lemma 5 with E = 0; exact k_zeta = 15 + g_hi, k_g = 9/2), 3e5 random pairs in the box | max ratio in [0.95, 1 + 1e-9] (the bound must be nearly reached) | planted |
| `lip_real` | the same with the real f, declared k_zeta(g_max) = 16 + 1.01 g_max, k_g = 4.74 | max ratio <= 1 | numerical evidence |
| `class_chain` | 33 RK integrations (DOP853, rtol 1e-12) of (1) in Theorem A's class, eta0 in {32, 45, 101, 381}, zeta0 in {-1/4, 0, 1/4}; all pairs with the same eta0 (123 in total): |z| <= k1 (1+t); Theorem A (c); |xi'| <= k' sigma (1+t)|xi| + k''|lam| with k1 from (G_end e^{9 sigma_end/4})^2 | all three max ratios <= 1; class membership u0 <= 1/1000 enforced | numerical evidence |

Not code-checked: the convexity of the box at fixed sigma (note §1.3), the mean value step (§1.4–§1.5) and the monotone sup
of h(t) (§1.2) are by hand; `k1_plant`, `kp_plant` and `kpp_plant` test the formulas those steps give at their equality cases.
The certified k_zeta, k_g (#418) are not re-certified here; `lip_real`, `class_chain` and `lower_hand` only test that they are
not violated and not below the hand lower bounds.

## Mutations (`--mutate=NAME`), the checks that must fire, and the development-run effect

| mutation | what it breaks | must fire | development run (before this README) |
|---|---|---|---|
| `k1-first-only` | k1 without the 50 ubar term | `eta1_eight`, `k1_plant` | eta1 = 79, 137, 114, 307, 3026, 344154, 9526, 2936833; plant sup 158.16 at eta0 = 1000 |
| `k1-second-only` | k1 without the (1/4)/(1 + ln eta0) term | `eta1_eight`, `k1_plant` | eta1 = 74, 84, 111, 323, 3596, 474767, 4173, 1319640; plant sup 1.1415 at eta0 = 32; also `class_chain` (|z| ratio 90.8) |
| `halve-k1` | k1/2 | `eta1_eight`, `k1_plant`, `class_chain` | eta1 = 55, 94, 78, 223, 2495, 331549, 6620, 2053879; plant sup 2.0; |z| ratio 1.754 |
| `kp-drop1` | k' = k_zeta k1 (drops the 1) | `eta1_eight`, `kp_plant` | eta1 changes by 1 only at F = 1 (113) and F = 128 (474766); `kp_plant` max 1.0153 |
| `kpp-nofac2` | k'' = g_hi k_g (drops the 2) | `class_chain`, `kpp_plant` | eta1 unchanged (k'' term negligible there); (R4) ratio 1.530; planted ratio 2.0 |
| `eps-t1` | (2t + 1) in place of (2t + 3) | `eps_form`, `eps_deriv`, `eta1_plant`, `eta1_eight` | sympy diff e^{-2t}/2; eta1 = 72, 125, 103, 299, 3394, 457562, 9044, 2842838 |
| `eps-drop2` | k'' sigma^2/4 in place of /16 | `eps_form`, `eta1_plant` | quad rel diff 0.153; eta1_eight unchanged (k'' negligible); planted N = 7 gives 10 |
| `halve-kz` | declared k_zeta halved | `eta1_eight`, `lower_hand`, `lip_plant`, `lip_real` | eta1 = 54, 94, 78, 223, 2494, 331549, 6620, 2053879; Lipschitz ratios 1.989 (plant), 1.872 (real) |
| `halve-kg` | declared k_g halved | `lower_hand`, `lip_plant`, `lip_real`, `class_chain` | ratios 2.000 (plant), 1.902 (real); (R4) 1.530; eta1 unchanged |
| `phi-sign` | sign of (kappa - M) in Newton's Phi | `lower_hand`, `root_xcheck` | e differs by 4.3e-3 from the polynomial root; ratio 0.999 vs 15.001 |

`--controls` runs the nominal case, then each mutation, and exits non-zero unless every declared check fires.
`kp-drop1` is nearly invisible to `eta1_eight` (the 1 + k1 factor changes eta1 by 1 in two cases), which is why `kp_plant` was added.

## Development record (changes made after seeing results; none loosened a bar to pass a real reading)

1. `eta1_plant`: the first root-finder for the mixed plants was a secant from a start value; it failed to converge. Replaced by a
   bisection on [0, 40] (200 halvings). No bar changed.
2. `lower_hand`: first run used sigma = 1e-9 for every g with tolerance 1e-5 (1+g); it failed at g = 16384 because E's O(u^2)
   part is 0.27 there (sigma (1+g)^2 = 0.27). Changed to sigma = 1e-9/(1+g)^2, so that part is < 1e-9, and the tolerance was
   tightened to 1e-6 (1+g). Not loosened.
3. `class_chain`: the first class for eta0 = 101 had G0 = 5, which violates u0 <= 1/1000; replaced by G0 = 3. The membership check stays.
4. `kp_plant`, `kpp_plant` were added after the mutation development run showed `kp-drop1` fires only by a margin of 1 in eta1 and
   `kpp-nofac2` only through `class_chain`. Their bars come from the proof's equality cases (§1.4, §1.5).
5. The integration status check in `traj` (status 0, all output times) was added.

## Reproduce

From `notes/warp` of the worktree:

    python -I conical_review_constants.py                  # all 12 checks, about 5 s
    python -I conical_review_constants.py --controls       # nominal, then each of the 10 mutations, about 15 s
    python -I conical_review_constants.py --mutate=kp-drop1 --only=kp_plant,eta1_eight
