# I418-mac: interval enclosures of Theorem E's constants k_zeta, k_g, k', k'' and the contraction eps <= 1/2

Machine: the coordinator's Mac (Apple M5, 32 GB, shared), task agent negative-mass-mac-i418-me.
Issue: https://github.com/nmoinvaz/negative-mass/issues/418 (from #180's recommended task 4).
Code: `notes/warp/conical_params_constants.py` on branch `wip/i418-theorem-e-constants` of negative-mass (worktree
`~/Source/negative-mass-i418`), run with `~/Source/negative-mass/.venv/bin/python -I` (mpmath 1.3.0, sympy 1.14.0).
This README was written after the development runs and before the run of record, with the script frozen at the sha256
below.

## What the folder holds

    README.md     this file: checks, bars, mutations, planted truth, assumed facts, development record
    logs/         every run's output, timestamped, never overwritten (main_*, controls_*, script_sha256_*, *.rc)

## What is computed

Theorem E of `notes/warp/conical_params.md` §5 needs constants with |f_zeta| <= k (|zeta| + sigma), |f_g| <= k sigma,
|z| <= k1 (1 + t), and then (8): |xi'| <= k' sigma (1 + t) |xi| + k'' |lambda|, with eps(t) = k' sigma (2t+3)/4 +
k'' sigma^2/16 and Xi <= eps Xi. The script encloses

- k_zeta(g_hi) = sup |f_zeta| / (|zeta| + sigma) over |zeta| <= 1/2, u <= 1/500, g <= g_hi, through f_zeta = -zeta + D
  with D = y e - e_omega - 2 sigma y, and the root e of the cubic P on the huge branch (parametric interval Newton on
  eps = e/u in [-77/25, 77/25]; existence and uniqueness by N(X) in X at the first step);
- k_g = sup (y^2/2) |e_b| = sup |f_g| / sigma over |zeta| <= 1/2, u <= 1/500, all g;
- k1 = 1.14 eta0^2 max((1/4)/(1 + ln eta0), 50 u_bar) from Theorem A (c), u_bar = e^{9 sigma0/2} sigma0 (1 + g_hi);
- k' = k_zeta (1 + k1), k'' = 2 g_hi k_g (|g1 - g2| <= 2 g_hi |lambda|, G <= G_inf = F_inf along both solutions);
- for the eight (F_inf, C, eta_R) of the table of `conical_params.md` §6: eta1 = the least integer >= eta0 with
  eps(eta1) <= 1/2, so Xi <= eps Xi gives Xi = 0 for t >= ln eta1.

Decisions use fixed-point interval arithmetic on Python integers (100 bits, outward rounding) and exact Fractions.
mpmath and sympy appear only in checks, except `mpmath.iv.log` for ln bounds (rigorous, 60 digits).
Branch and bound is best first with no pruning: U = the largest cell bound over all leaves (a certified upper bound of
the supremum), L = a rigorous lower bound (an enclosure's lower end at a point, same code path). It stops when
U <= 1.05 L or at 600000 cells.

## Declared constants and bars (set before the run of record; the checks prove them)

| name | value | meaning |
|---|---|---|
| A, B | 16, 101/100 | k_zeta(g_hi) <= A + B g_hi for every g_hi >= 0 (certified by `kzeta_affine`) |
| k_g | 237/50 = 4.74 | declared after the k_g development run (U 4.7339, L 4.5181) |
| FACTOR | 21/20 | U <= FACTOR L at the stop of a B&B run |
| FACTOR_MP | 11/10 | per-g U <= FACTOR_MP times the mpmath sample maximum |
| FACTOR_AFF | 23/20 | declared affine bound <= FACTOR_AFF L of the same run |
| TARGET | 1/2 | contraction eps <= TARGET |
| box | zeta in [-1/2, 1/2], u in [0, 1/500], eps in [-77/25, 77/25], theta in [0, 1] | Theorem A (a), (d) and Lemma 2 |
| ETA1_DECL | 79, 137, 114, 323, 3596, 474767, 9526, 2936833 | eta1 of the eight cases, pinned to +-2 % (set from the development runs) |

FACTOR, FACTOR_MP and FACTOR_AFF have the values they had when the file was first written; none was changed after a
failure.

## Checks, bars and mutations

Every check prints PASS or FAIL and the script exits 1 if any fails. `--mutate=NAME` plants a break. `--controls` runs
the union of the declared groups unbroken (must pass), then each mutation as a subprocess on its declared groups, and
requires exit 1 and every declared check-name prefix among the FAIL lines.

| check (group) | what it does | bar | broken by (development effect) |
|---|---|---|---|
| `iv_fuzz` | 4000 random raw 100-bit intervals: add, sub, mul, negated mul, sq, recip, integer mul, `IV.of`; exact Fractions at the endpoints and inside | 0 containment failures; product no wider than the corner spread + 4 ulp | `iv-nearest`: 583 failures |
| `symbolic` | sympy expansion of 4 a^2 P(-x) with a^2 = sigma b; Phi/u and its partials in e, omega, b at 24 exact points | exact value inside the code's enclosure | `phi-sign`: fails |
| `mp_root` | 150 points: the unique root of P with abs(e) <= 77u/25 from `mpmath.polyroots` (no start value) | inside the Newton enclosure (+- 1e-22); root unique | `phi-sign`: fails |
| `mp_deriv` | 120 points: f_zeta = -zeta + D and f_g = sigma (y^2/2) e_b against `mpmath.diff` of f built from the cubic (h 1e-25) | inside the enclosure (+- 1e-20 relative) | `deriv-sign`: fails |
| `planted_ratio_*`, `planted_affine_*`, `planted_kg_*` (planted) | the same B&B on Plant1 and Plant2 (closed-form root; Plant2 nonlinear in e): sup ratio = 15 + g_hi at g_hi 1e-3, 1, 100, 16384; affine sup (B = 101/100) = 15; k_g sup = 9/2 | truth in [L, U] and the B&B stop met | `bnb-drop` (keeps one child per split): fails ratio and affine |
| `planted_root` (planted_newton) | six planted roots (three cells, two models) | all inside, widest < 1e-20 | `newton-midderiv`: fails |
| `planted_noroot` | Neg1: Phi = -(eps - 16/5)^3, root outside the box; Newton must return None | None at a point and at a cell | `newton-nocheck`: fails |
| `planted_double` | Neg2: double root inside the box; Newton must return None | None at two points | `newton-nozero`: fails |
| `kzeta_affine` (kzeta_aff) | certified sup over all g of ratio - B (1/theta - 1) | U <= A = 16 <= FACTOR_AFF L | `halve-kz` (A = 8): fails |
| `kzeta_g<g>` (kzeta), four g_hi | per-g enclosure [L, U] against an independent mpmath sample S (corners and 100 random points) | L <= A + B g <= FACTOR_AFF L, S <= declared, S <= U <= FACTOR_MP S | `halve-kz`: fails at 4 of 4 |
| `kg` | enclosure [L, U] of k_g against sample S | U <= 237/50 <= FACTOR L, S <= U <= FACTOR_MP S | `halve-kg`: fails |
| `class_numeric` (numerical evidence) | 36 RK4 integrations of (1) (eta0 45, 381): |z| <= k1 (1 + t) and (8) at 8712 pairs of states | max ratios <= 1 | `halve-k1`: |z| ratio 1.754; `halve-kg`: (8) ratio 1.684 |
| `class_fz` (numerical evidence) | same integrations: |f_zeta| <= k_zeta (|zeta| + sigma) by central difference | max ratio <= 1 | `halve-kz`: 1.971 |
| `eps_quad` (contraction) | eps(t) formula against `mpmath.quad` of k' int sigma (1 + s) ds + k'' int sigma^2/4 ds at four t | relative difference < 1e-12 | `eps-t1` (2t + 1): 0.2267; `eps-drop2` (no k'' term): 22.2 |
| `contraction` | per case: box (sigma0 (1 + F^2) <= 1/1000, u_bar <= 1/500), eps(eta1) <= 1/2 < eps(eta1 - 1), eps decreasing on a grid beyond | all 8 cases | (the pin below) |
| `contraction_pin` | eta1 against ETA1_DECL | within 2 % in all 8 | `halve-k1`, `halve-kz`, `eps-t1`: fail |

Declared mutation-to-check map (`DECLARED` in the script): iv-nearest -> iv_fuzz; phi-sign -> symbolic, mp_root;
deriv-sign -> mp_deriv; newton-nocheck -> planted_noroot; newton-midderiv -> planted_root; newton-nozero ->
planted_double; bnb-drop -> planted_ratio, planted_affine; halve-kz -> kzeta_affine, kzeta_g, class_fz,
contraction_pin; halve-kg -> kg, class_numeric; halve-k1 -> contraction_pin, class_numeric; eps-t1 -> eps_quad,
contraction_pin; eps-drop2 -> eps_quad. 12 mutations.

## Planted truth (before f_zeta and f_g are read)

Plant1 has a linear Phi with a closed-form root e0 = -2 sigma - (b - sigma) omega, so D = -sigma (4y + g - 1) and
e_b = -omega; the supremum of |f_zeta|/(|zeta| + sigma) over the box is 15 + g_hi and of (y^2/2)|e_b| is 9/2 (hand).
Plant2 multiplies Phi by (1 + e): same root, nonlinear, so Newton iterates. Both run through the same `bnb`,
`cell_eval`, `newton`, `ObjRatio`, `ObjKg` as the real cubic. Control pass criterion: truth in [L, U] at the stated
stop. Real f_zeta, f_g are read only after these pass.

## What the code proves, and what it assumes

The code encloses, in outward-rounded interval arithmetic, the three suprema over the box above and checks eps(eta1)
<= 1/2 from the declared constants. The status word *certified* applies to: the enclosures of k_zeta (per g_hi and
affine in g_hi), of k_g, and the exact-rational contraction arithmetic given the declared constants. It does not apply
to anything sampled (`mpmath` samples, `class_numeric`, `class_fz`: *numerical evidence*).

Assumed, not proved by the code:
1. Theorem A (a)-(e) of `conical_attraction.md`: y in [7/2, 9/2], |zeta| <= 0.451, u <= u_bar, |z| <= 1.14 eta0^2 (|zeta0|
   + 50 u_bar tau), G increasing to G_inf (so G <= F_inf along both solutions).
2. Lemma 2: |e_hat| <= u (51/25 + (181/50)/y) <= (538/175) u < (77/25) u on the huge root; Lemma 1's gap, so the unique
   root in [-77/25, 77/25] u is the huge one.
3. P's coefficients, the identity Phi = 4 a^2 P(-x), and formula (1) (f = -zeta^2/2 + y^2 e/2 - sigma y^2, zeta' = -2 zeta
   + f) as printed in `conical_params.md` §1 and `conical_attraction.md` §1-2 (the code is built from the text; it does
   not import `conical_params.py` or `conical_attraction.py`).
4. The proof of Theorem E up to (8), including the mean value step, |z| on the segment <= max, and (1 + k1 (1 + t)) <=
   (1 + k1)(1 + t) for t >= 0.
5. The eta_R table of `conical_params.md` §6 (eight triples typed in the script).
6. The region |zeta| <= 1/2, u <= 1/500 contains the class (Theorem A gives 0.451 and 1.0046e-3).
7. Independence: the mpmath checks share P's coefficients and the definition of f (item 3) with the code; they do not
   share the interval machinery or Newton.

## Development record (disclosed; nothing below was read from the run of record)

- k_g was first declared 5; `decl <= 1.05 L` failed at L = 4.5181 (the constant had always been meant to be set after the
  development run); the bar was kept and the constant became 237/50.
- The first per-g condition required U <= declared affine bound; it failed at g_hi 100 (U 120.88 > 117) and 16384
  (U 17164.84 > 16563.84) because U is within 1.05 of L while the affine line sits above L by only ~1 %. The condition
  became L <= declared, S <= declared, S <= U (the affine run certifies U <= A + B g for all g). The factors were
  unchanged.
- `contraction` first failed on an unsorted monotonicity grid; sorted. `ln_bounds` compared a float with a tight
  rational enclosure; now a tolerance check.
- The mpmath samplers raised ZeroDivisionError at theta = 1 (b = 0); they use theta = 1 - 1e-9.
- My prediction that `newton-midderiv` fires `planted_double` was wrong: it fires `planted_root`; the map follows the
  observed effect.
- `class_numeric` alone did not fire under `halve-kz` ((8) max ratio 0.8434 against 0.8429 nominal: the k'' term
  dominates at the sampled pairs). `class_fz` was added for that.
- `planted_double` had no mutation; `newton-nozero` was added.
- ETA1_DECL was set from the development contraction run, so `contraction_pin` pins values already seen; it guards
  against a change of constants, it does not certify.
- The development run of `newton-midderiv` inside the full planted group ran for minutes; I stopped my own processes
  and split `planted_newton`.
- A development controls run was restarted after `newton-nozero` was added; the killed logs are kept in my scratchpad.

## Frozen script

`notes/warp/conical_params_constants.py` sha256 e54ce5a283903641aabf763fefd8a925805ea403ca96ac58d539940d2be6e795
Run: `bash conical_params_constants_run.sh <raw>/logs` from `notes/warp` (two detached nice-10 processes: the full
check list, and `--controls`).

## Result (added after the run of record; nothing above is changed)

Run of record 20261129T085313, script sha256 e54ce5a283903641aabf763fefd8a925805ea403ca96ac58d539940d2be6e795
(equal to the frozen sha above and to `logs/script_sha256_20261129T085313.txt`). Two detached nice-10 processes, started
from `notes/warp` by `conical_params_constants_run.sh`.

| process | log | exit code | result |
|---|---|---|---|
| full check list | `logs/main_20261129T085313.log` | 0 | 30 checks run, 0 failed (about 2 min; `kzeta_aff` 102 s) |
| `--controls` | `logs/controls_20261129T085313.log` | 0 | nominal run passes; 12 mutations, 0 missed, each FIRED on its declared checks |

The checks, the table and the eight case lines of the main log are equal, line for line, to the last development run
(dev12, same sha); nothing was changed between the development gate and the run of record.

Enclosures (L = rigorous point lower bound, U = certified upper bound, sample = independent mpmath maximum):

| constant | declared | [L, U] | sample | cells |
|---|---|---|---|---|
| k_zeta(g) - 1.01 g, all g | A = 16 | [15.001996, 15.752082] | - | 198815 |
| k_zeta(g_hi = 0.001) | 16.00101 | [15.00299, 15.542312] | 15.00299 | 7 |
| k_zeta(g_hi = 1) | 17.01 | [16, 16.782238] | 16 | 123 |
| k_zeta(g_hi = 100) | 117 | [115.19447, 120.8813] | 115.19447 | 55 |
| k_zeta(g_hi = 16384) | 16563.84 | [16431.828, 17164.84] | 16431.828 | 59 |
| k_g | 4.74 | [4.5180541, 4.7339151] | 4.5180541 | 27 |

Contraction: eps(t) <= 1/2 on t >= ln eta1, eta1 = 79, 137, 114, 323, 3596, 474767, 9526, 2936833 for the eight (F_inf,
C, eta_R) = (0.001, 0, 32), (0.5, -100, 56), (1, 0, 45), (3, 0, 101), (12, 0, 381), (128, 0, 4048), (0.1, -1e5, 4173),
(0.001, -1e8, 1319640); eps(eta_R) is 2.4 to 4629, so the contraction does not hold at eta_R; eta1 is 2.2 to 117 times
eta_R. `contraction_pin` passes with the declared eta1 (declared after the development run, as disclosed above).

Numerical evidence (not bounds): `class_numeric` max ratios 0.8772 (|z| <= k1 (1 + t)) and 0.8429 ((8)); `class_fz`
0.9856.

Nothing failed and no bar was changed. Discrepancies with the repository's text are in
`notes/warp/conical_params_constants.md` §7 of the branch `wip/i418-theorem-e-constants` (the compact set |zeta| <= 1,
sigma <= 1/1000 against the box used; the e^{|lambda|} factor of (8) not needed; eta1 above eta_R).
