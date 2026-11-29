# I484-mac: second implementation of #168's and #180's interval constants (M4, M5, M6, M13, M14, M15, E_bound): checks, bars, mutations, logs

Machine: the coordinator's Mac (Apple M5, 32 GB, shared), task agent negative-mass-mac-i488-me (the same session did #488 first).
Issue: https://github.com/nmoinvaz/negative-mass/issues/484 (review of #168's interval constants for Theorem D; from #416's task 3).
Code: `notes/warp/conical_review_constants_484.py` on branch `wip/i488-review-constants` of negative-mass (worktree
`~/Source/negative-mass-i488`), run as `python -I` with `~/Source/negative-mass/.venv/bin/python` (3.14.7, mpmath 1.3.0, numpy 2.5.4).
The hand derivation is `notes/warp/conical_review_constants.md` §5, committed (1b9118a) before `conical_attraction.py`, `conical_params.py`
and the coordinator's `ind168.py` were opened. This README was written after the development runs and before the run of record, with the
script frozen at

    sha256 ff2f6ca458448c772fb515316094318c5a9f7c119a13beed3097989503314b41  conical_review_constants_484.py

Commits on `wip/i488-review-constants`: 1b9118a (note §5, hand derivation), f575e0a (note §6–§7), 07d6def (script, note §8). Run of record
stamp 20261129T104835 (script sha256 above, unchanged since the hash was taken): 12 of 12 checks pass (exit 0), the table of every constant is in
`logs/main_20261129T104835.log`; `logs/controls_20261129T104835.log`: nominal passes and all 15 mutations fire their declared checks (the detached process's exit code
was not captured; every line is OK). The development record's item 6 and the claim "15 mutations" hold.

## What the folder holds

    README.md   this file
    logs/       main_<stamp>.log (all checks, then the table of every constant), controls_<stamp>.log (nominal, then each mutation); never overwritten

## What is shared, and what is not

Shared by statement: P, kappa, mu, c, M and the boxes as defined in `conical_attraction.md` §1–§2 and §5 (text), the stated bounds (the
objects under review), Lemma 3's identities (re-derived by hand in note §5.1), formula (1). Not shared: no import of `conical_attraction.py`,
`conical_params.py` or `ind168.py`; the arithmetic is `mpmath.iv` at 50 digits (their fixed-point/Fraction classes are not used), the
branch and bound is the script's own. The roots in `lemma1_roots`, `ehat_roots` come from `mp.polyroots` of P (the definition), not from the fixed-point form.

## What a result means

For each claim "sup f <= s" (or "inf f >= s") on a box the prover returns U, a certified upper bound (the largest cell upper end of
the interval enclosure of f; for an inf, the lower end), and L, a rigorous point value (the lower end of an interval evaluation at a
point of the box), so that L <= sup f <= U. PROVED if U <= s (+1e-40, see the development record), REFUTED if L > s. The hand value
(note §5.1) is the closed-form extremum; `hand` requires L <= hand <= U and a gap of at most 1e-5 relative.

## Checks, bars, mutations (each can fail)

| check | what | bar (written before the run of record) | status |
|---|---|---|---|
| `plant` | the same prover on functions with a known sup: 4 th (1 - th) (sup 1, interior); (1 - 2 th)^2 w/(1 - u (1 - 2 th)) (sup 2000/3493, corner); 4 x/(1 + x^2) y/(1 + y^2) on [0, 3]^2 (sup 1, interior); -(x - 1/3)^2 (sup 0) | L >= sup - gap, sup - 1e-12 <= U <= sup + gap, PROVED at sup + 3 gap, REFUTED at sup - 3 gap; gap 1e-5 (1e-2 for the 2-variable interior plant) | planted |
| `m4` | Lemma 1 / M4 on the cube sigma, b in [0, 1/500], a in [0, 1/1000], \|w\| <= 100 (\|w\| <= 1/2 for (E)): kappa in [0.998, 1.002], mu >= 0.99, c <= 1.01, M >= 0.798, 4M - 3 kappa >= 0.1859, 32 a^2 P(-1/(4a)) <= -0.594, P(+-2) <= -2.1, P'(2) < 0, c^2 + 16 a kappa + 8 a c <= 1.0321, P(0), P(+-1/2) >= 0.496 (14 claims) | every claim PROVED | certified |
| `m5` | Lemma 2 / M5 on the simplex sigma = u f, b = u (1 - f), u <= 1/500: the y^2, y and constant coefficients <= 2.0362 u, 2.0041 u, 0.03206 u (3 claims) | PROVED | certified |
| `m6` | Theorem A's chain by `iv.exp`: c_e <= 58, c_f <= 50, u_bar <= 1.0046e-3, B <= 0.451, H <= 0.129, e^H <= 1.14, (1/y0^2 - 1)/2 <= -0.464 | each U <= stated | certified |
| `m13` | Regime B: R2 <= 0.01208, R1^2 <= (3e-5)^2, R0^3 <= 0.0035^3 over sigma, b, a, \|y\| <= 1/50 | PROVED | certified |
| `m14` | small side: (2 sigma + 4a)/\|w\| <= 0.016 for \|w\| >= 1/2, so (ln\|w\|)' <= -1.984 | PROVED | certified |
| `m15` | huge side: inf L(y) >= 1.4923 on [1/50, 1], inf y L(y) >= 0.1062 on [1, 15/4], sup U(y) <= -0.1042 on [17/4, 9/2], and U' = -1/2 + alpha u/2 < 0 exactly (so also on [17/4, inf)) | PROVED | certified |
| `eb` | E_bound: sup(-E/u^2) <= 0.6140 and sup(E/u^2) <= 0.6140 over theta, u <= 1/500, w in [4/9, 4/7], eps in [-77/25, 77/25], with E/u^2 the rational function (E3) derived by hand | PROVED | certified |
| `eb_rational` | 51/25 + 181/175 = 538/175 < 77/25 (exact) | holds | exact |
| `hand` | 25 hand values of note §5.1 against tight enclosures (cell budget 40000) | L <= hand <= U to 1e-30 relative and gap <= 1e-5 relative | certified, two-way |
| `lemma1_roots` | 1500 random points (u <= 1/500, a^2 = sigma b, \|w\| <= 100) with `mp.polyroots` of P | exactly one real root <= -1/(4a); others in (-2, 2), none if \|w\| > 1.05; two in (-2, -1/2), (1/2, 2) if \|w\| <= 1/2 | numerical evidence |
| `ehat_roots` | 1200 random points: \|ehat\| <= u (alpha y^2 + beta y) for y in [1/50, 40]; the three y' bounds of M15; for y in [7/2, 9/2]: E from the root equals (E3) to 1e-25, \|e\| <= (77/25) u, \|E\| <= (2000/3493) u^2 | no violation | numerical evidence |

## Mutations (`--mutate=NAME`), the checks that must fire, and the development-run effect

A `tight-*` mutation moves each stated bound of its group to 1e-3 relative past the hand value, so that the claim is false (a constant
tightened past its true value). It must give REFUTED (L > bound), not merely UNDECIDED.

| mutation | what it breaks | must fire | development run (before this README) |
|---|---|---|---|
| `tight-m4` | the 14 bounds of M4 tightened past their true values | `m4` | every claim REFUTED, e.g. kappa <= 1.001 (true 1.002), 4M - 3 kappa >= 0.1982 (true 0.198) |
| `tight-m5` | the three Lemma 2 coefficients | `m5` | REFUTED: 1.998 (true 2), 2.002 (true 2.00401), 0.031968 (true 0.032000032) |
| `tight-m6` | the seven chain values | `m6` | each value exceeds its tightened bound (u_bar 1.00451e-3 > 1.0045e-3) |
| `tight-m13` | R2, R1^2, R0^3 | `m13` | REFUTED all three |
| `tight-m14` | 0.016 -> 0.015984 | `m14` | REFUTED |
| `tight-m15` | the three y' bounds and U' | `m15` | REFUTED all three, U' not negative |
| `tight-eb` | K_E-type bound 0.6140 -> 0.572 (true 0.572573), and 3.074 for 538/175 | `eb`, `eb_rational` | REFUTED (L 0.572574 > 0.572001) |
| `bnb-nosplit` | the prover evaluates the whole box only | `plant`, `m4`, `m5`, `m13`, `eb`, `hand` | e.g. m4_M UNDECIDED, plant 4 th (1 - th) bound 4 |
| `bnb-drop` | the prover drops the child with the larger upper end | `plant`, `hand` | plant U below the true sup (KE-shape [0.5725737, 0.5714286]); hand values outside their enclosures |
| `E3-sign` | the (1 - 2 th)^2 w term of (E3) with the other sign | `hand`, `ehat_roots` | hand eb_neg 0.5726 vs [0.3305, 0.3305]; E differs from the root's by 0.24 |
| `m5-coef0` | constant coefficient 16 u f (1 - f) in place of 64 | `hand` | sup 0.008 against hand 0.032 (the claim still PROVED: smaller function) |
| `m13-R2-nomu` | R2 without the mu factor | `hand` | 0.012024 against hand 0.012036 |
| `m15-L-nosigma` | L without the -sigma y term | `hand` | 1.49434 against hand 1.49234 |
| `lemma1-bound` | Lemma 1 conclusion demanding three small roots | `lemma1_roots` | 213 violations of 1500 |
| `lemma2-alpha1` | alpha = 1 in Lemma 2 | `ehat_roots` | 49 violations, ratio up to 1.58 |

`--controls` runs the nominal case, then each mutation, and exits non-zero unless every declared check fires.

## Development record (changes made after seeing results; none loosened a bar to pass a real reading)

1. `plant`: the third plant was first x y/(1 + x^2 + y^2) on [0, 2]^2 with sup 1/3 at (1, 1). The prover returned 4/9 and REFUTED my
   claim: the maximum is at the corner (2, 2), the planted truth was wrong, not the prover. Replaced by 4 x/(1 + x^2) y/(1 + y^2) on [0, 3]^2
   (sup 1 at (1, 1)). The verdict offsets were first +-1e-9 (UNDECIDED at 200000 cells for an interior maximum with a repeated variable:
   the enclosure excess is linear in the cell width); changed to +-3 gap with gap 1e-5 (1e-2 for the 2-variable plant).
2. The prover: heap ties broken most-recent-first (breadth-first ties over flat variables blew up), the split rule changed twice (smallest
   larger child, then the variable whose midpoint-freezing lowers the enclosure most; the first stalled on P(+-2) at U = -2.192), a greedy
   coordinate ascent over the cell's faces added for L (without it L stayed at the root midpoint for monotone claims), the stopping
   tolerance made relative to the hand value.
3. SLACK = 1e-40: a claim that is an exact equality at a corner (kappa <= 1.002, M >= 0.798, 0.016) cannot be proved by outward
   rounding; it is accepted when U <= stated + 1e-40 (the 50-digit rounding is below 1e-45). `hand` checks those equalities against exact rationals.
4. The sign of the hand tolerance in `hand` (negative values) was wrong in the first version.
5. The hand values of P(+-2), P(+-1/2) and the constant coefficient of Lemma 2 were refined by hand (exact -2.991984, -2.984016, 1/2,
   1/2 - 7/4 a, 0.032000032) after the first commit of note §5.1 (crude bounds there) and before the code of #168 and #180 was opened.
6. Mutation runs are one per process; `lemma2-alpha1` was run last and finished after the tool's 600 s limit (nothing was lost).

## Reproduce

From `notes/warp` of the worktree:

    python -I conical_review_constants_484.py --table          # all 12 checks (about 45 s), then the table of every constant (about 60 s)
    python -I conical_review_constants_484.py --controls       # nominal, then each of the 15 mutations (about 12 min)
    python -I conical_review_constants_484.py --mutate=tight-m4 --only=m4
