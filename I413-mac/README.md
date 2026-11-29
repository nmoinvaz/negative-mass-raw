# I413-mac: an independent derivation of #378's six free weight-8 masters (review for #413)

Machine: the coordinator's Mac (Apple M5, 32 GB, shared and loaded), runner `negative-mass-mac-i413-me`, 2026-11-29.
Issue: https://github.com/nmoinvaz/negative-mass/issues/413
Code: `notes/wormhole_largeD/omega7_weight8_review.py` on branch `wip/i413-review-378` of `nmoinvaz/negative-mass`
(base origin/main 09ac7ea; this README and the planted/mutation development runs belong to commit f9a2075, pushed before any weight-8 value). Python is `~/Source/negative-mass/.venv/bin/python` (mpmath, no other package).

This README is written and pushed before any weight-8 master is computed. The script is the only code under test.
Everything below the line "Real reading" is filled in after the run.

## What is asked

Re-derive five of the six free weight-8 masters of #378, `<lt^2 th C P12>`, `<lt^3 C K2>`, `<lt^3 th^3 C>`,
`<lt^4 th K2>`, `<lt^5 D3>`, `<lt^5 th C>` (the sixth is done too, it costs nothing extra), as pi times an exact combination of
pi^8, pi^2 zeta(3)^2, zeta(3) zeta(5), zeta(5,3), by a route that shares neither #378's relation solver nor its MZV module.
Compare with #378's closed forms only at the end. Exact agreement is required. A perturbed relation must fire.
Notation: lt = ln(2 cos th), C = Cl2(pi - 2 th), D3 = Cl3(pi - 2 th) + 3 zeta(3)/4, K2 = int_0^th lt^2, P12 = Re S_{1,2}(-e^{2 i th}),
`<f>` = int_0^{pi/2} f dth.

## Disclosure of a slip

Before computing anything I read `notes/wormhole_largeD/omega7_weight8.md` whole, so I saw #378's six closed forms
(its coefficient table) and its statements (rank 63 of 64, the zeta(6,2) relation, zeta(5,3) in 98 of 124 masters). The brief
wanted the definitions only. The comparison is therefore not blind. What stands in for blindness: the route has no free
parameter, nothing in it was fitted to a value I saw, and every stage has a planted control with a known answer from #377 or from
an exact identity (below). The script reads #378's numbers only in its `cmp` part, which runs last.
I also read `omega6_masters.md` (#377), whose five weight-7 closed forms are the planted truth of PLANT7.
I did not open `order8_masters_mzv.py`, `order9_reduce*.py` or any other #378/#379 code.

## Method, in one paragraph

Put x = -e^{2 i th}. Then f = ln(1 - x) = lt + i th, L = Li2(x) = (th^2 - zeta2/2) - i C, Re Li3 = D3 - 3 zeta3/4,
Im Li3 = -zeta2 th + 2 th^3/3, S = S_{1,2}(x). Each real generator is a polynomial in (th, L, Li3, S) with coefficients in
Q(i)[zeta2, zeta3], by the inversion identities conj L = -L - zeta2 + 2 th^2, conj Li3 = Li3 + 2 i zeta2 th - (4i/3) th^3,
conj S = -S + Li3 - 2 i th L + (4i/3) th^3 + zeta3 and K2 = Im S + th^3/3 (all derived by differentiating in th, constants fixed
at th = 0; each is also checked numerically, ID). Route B avoids the inversion identities: it takes Re/Im of the product (fL, S, ...)
directly. For H a monomial in (f, L, Li3, S) the generating function
F_H(b, e) = (1/pi) int_{-pi/2}^{pi/2} (2 cos th)^b e^{i e th} H(x) dth = a_0 G - G sum_{n>=1} a_n (v/n) prod_{j<n}(1 - v/j) / prod_{j<=n}(1 + u/j),
u = (b + e)/2, v = (b - e)/2, G = Gamma(1+b)/(Gamma(1+u) Gamma(1+v)), a_n the Taylor coefficients of H, is expanded in (b, e) with
exp(E) of harmonic sums; the sum over n is an Euler sum zeta(p, c) of depth <= 3, reduced with the Data Mine table `mzvlow.h`
(sha256 eb5a2bc80b975ff3684eb2136c56a280024e23a65ec18424fec900da41f2fea6, from `I414-mac/papers/datamine`, read-only) and my own duality. The
moment int lt^j th^m H = pi (-i)^m j! m! [b^j e^m] F_H, and the master is half the full circle.

Shared with #377/#378: the notation and the six master definitions (from the note); the Beta-integral idea (a generating function
in b = exponent of 2 cos th, and the Euler-sum evaluation of the n-sum); the Data Mine table as a third-party source (#414/#415
already compared #378's MZV values with it); Python, mpmath, `fractions`. Not shared: the relation solver, the MZV module, the
IBP/chain/F-polynomial code, the choice of masters' representation.

## Checks, bars and what each shows

All exact (rational coefficient equality) unless a bar is given. Any control that fires on real data stops the work until the cause
is known; no threshold is loosened.

| Id | Check | Bar |
|---|---|---|
| TAB1 | sha256 of `mzvlow.h`; entries per weight 2..8 = 1, 1, 3, 4, 10, 16, 36 | equal |
| TAB2 | each of the 127 admissible words of weight 2..8 is in the table or its dual is: 71 + 56 | 0 missing |
| TAB3 | my iterated-integral evaluator (split at 1/2, reflection) against 7 classical values at 45 digits | 1e-40 |
| TAB3b | the evaluator against brute-force partial sums, 7 values with outer power >= 4 | 1e-9 |
| TAB4 | all 127 values (table or my duality) against the evaluator at 40 digits | 1e-33 |
| TAB6 | stuffle products of table values at weight 8 (7 products) | exact |
| TAB7 | shuffle products of table values at weight 8 (7 products) | exact |
| ALG1 | my stuffle against exact nested sums, 776 products, N = 7 and 11 | exact |
| ALG2 | my shuffle against Cauchy products of series, 1872 | exact |
| ALG3 | Taylor coefficients of every monomial in (f, L, Li3, S) of weight <= 8, n <= 14, 490 | exact |
| ALG4 | the n-th term (v/n) exp(E) against direct expansion of the product, n <= 6, 210 coefficients | exact |
| ALG5 | G(b, e) through degree 8 against the Gamma ratio at (0.013, 0.021) | 1e-17 |
| ALG6 | F_H through degree 8 - weight against quadrature of the definition, 11 monomials; the residual at t(b0, e0) must scale as t^(D+1) (t = 0.04, 0.02) | ratio in 0.6..1.6 of 2^(D+1), residual < 1e-5 |
| ID | the polynomial forms of C, D3, P12, K2, f, L, Li3 and the four conjugation identities against the definitions, 4 angles, 40 digits | 1e-30 |
| PL-F | planted truth: H = f^m, every lt^j th^k with j + k + m <= 8, against the same integral with f = lt + i th (120 integrals, through weight 8 and zeta(5,3)) | exact |
| PL-L, PL-Li3 | planted: lt^j th^k L, and lt^j th^k Li3, against the polynomial parts th^2 - zeta2/2 and i(-zeta2 th + 2 th^3/3) | exact |
| PL-CONJ | int lt^j th^k H = (-1)^k int lt^j th^k conj(H) for every monomial H of weight <= 8 and W = 5..8 (404 identities) | exact |
| PL7 | PLANT7: the five weight-7 masters of #377, route A and route B, against #377's closed forms (planted truth); imaginary and parity-odd parts vanish; own quadrature (25 digits) against the closed form | exact; 1e-18 |
| M-AB | each weight-8 master by route A equals route B | exact |
| M-Z | the imaginary and parity-odd parts of each weight-8 master vanish | exact |
| M-Q | own quadrature of the definition of each master (25 digits, nested quad for K2) against the derived closed form | 1e-17 |
| CMP | #378's closed forms against mine, read last; also with one #378 coefficient changed by 1/1000 | exact; must fire when perturbed |

PL7 passes (both routes, all five, exact) in the development run before this README. It does not prove weight 8: zeta(5,3) enters
only at weight 8, which is why PL-F, PL-CONJ and M-Q are there.

## Mutations (`--mutate=NAME`) and their effect in a development run

Each mutation runs on planted data only (parts tab, alg, id, plant, plant7); no weight-8 master was computed before this table.
| Name | Change | Checks that fire in the development run (count of failing rows) |
|---|---|---|
| `table_z53` | z5z3 coefficient of zeta(6,2) in the table changed by -1/5 (a perturbed relation) | ALG6, PL-CONJ, PL-F, PL-L, PL-Li3, TAB4, TAB6, TAB7 |
| `dual_noswap` | duality reverses the word without swapping 0 and 1 | CRASH-plant, CRASH-plant7, CRASH-tab, TAB2, TAB4 |
| `stuffle_diag` | stuffle drops the merge term c1 + d1 | ALG1, ALG4, ALG6, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5, TAB6 |
| `shuffle_drop` | shuffle drops the interleavings that start with the second word | ALG2, ALG3, ALG6, PL-CONJ, PL-F, PL7-A, PL7-B x2, TAB7 |
| `en_shift` | H_n instead of H_{n-1} in the v part of E | ALG4, ALG6, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5 |
| `G_coef` | sign of the zeta(3) term of ln G flipped | ALG5, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x4 |
| `sign_sum` | the n-sum of F_H added instead of subtracted | PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5 |
| `theta_phase` | (-i)^m replaced by i^m in the moment | PL-CONJ, PL-F, PL-Li3, PL7-A x4, PL7-B x2 |
| `conjS_sign` | sign of the zeta3 term of conj S flipped | ID x3, PL-CONJ, PL7-A |
| `conjLi3_sign` | sign of the i zeta2 th term of conj Li3 flipped | ID x2, PL-CONJ |
| `K2_third` | K2 = Im S + th^3/6 instead of th^3/3 | ID, PL7-A x2 |
| `half_factor` | the master taken as the full circle instead of half | PL7-A x5, PL7-B x5 |
| `plant7_perturb` | one coefficient of #377 (z7 of <lt^4 D3>) changed by 1/1000: the planted comparison must fire | PL7-A, PL7-B, PL7-Q |

Notes on the table.

- `dual_noswap` first died with a `KeyError` before the crash wrapper existed. A crash is now a failed check (`CRASH-<part>`); the rerun
  in `dev/` shows it.
- `conjLi3_sign` does not fire PL7-A: the term i zeta2 th of D3 is odd in th and integrates to zero against lt^j, so the weight-7 and
  weight-8 masters of D3 are blind to it. ID and PL-CONJ fire. The same holds for `<lt^5 D3>` at weight 8.
- `theta_phase` does not fire PL-L (even moments only), and `PL7-B` fires on two of five masters.
- `table_z53` does not fire PL7: weight 7 never uses zeta(6,2). It fires PL-F, PL-L, PL-Li3 and PL-CONJ, so the weight-8 path does.
- The unmutated development run is `dev/base_nomut.txt` (49 checks, 0 FAIL, 14 s) and `dev/alg6_nomut.txt` (ALG6, 79 s under load 17).
  ALG6 is its own part (`--part=alg6`) so that the mutation runs finish; table_z53, stuffle_diag, shuffle_drop and en_shift ran it, the other mutation runs did not.
- `compare_perturb` (#378's c3 of `<lt^3 th^3 C>` changed by 1/1000, in the CMP part) cannot be run before a weight-8 value exists.
  Its development stand-in is `plant7_perturb`, the same code path against #377's weight-7 forms. Its real effect is recorded
  under "Real reading".

## Order of the real reading

1. `--part=tab,alg,alg6,id,plant,plant7` (no weight-8 master), output `omega7_weight8_review_output.txt`.
2. `--part=masters,quad`: the six masters by route A and route B, and my own quadrature of each definition. Nothing of #378 is read.
3. `--part=cmp`: #378's closed forms (from `omega7_weight8.md`, sha256 recorded), exact equality; then `--mutate=compare_perturb`.
4. Mutations on the real masters: `--part=masters --mutate=NAME` for table_z53, sign_sum, G_coef, conjS_sign, K2_third, half_factor;
   their effect on M-AB, M-Z and (with `quad`) M-Q is recorded.

A disagreement between mine and #378's is reported as a discrepancy with both numbers. It is not resolved by changing either side.

## Amendments to the checks, made after the planted runs and before any weight-8 value

- ALG6 first compared the series with quadrature at one point against a fixed tolerance. It failed because the series stops at
  degree 8 - weight (truncation, not an engine error). Replaced by the scaling test above.
- ALG3 first failed 137 of 490 on a float 0.0 in the test's own S series (empty `sum`). Fixed in the test; the engine was not changed.
- TAB5 (dual pairs inside the table) was vacuous (0 pairs) and is deleted.
- The summary of the earlier session carried `conj Li3 = Li3 - 2i(zeta2 th - 2 th^3/3)`, which has the wrong sign. The code uses
  `Li3 + 2 i zeta2 th - (4i/3) th^3` (derived two ways, checked by ID). The first version of the code already had the right sign.

## Amendment 2026-11-29 (after the reading): the script's `cmp` part parses #378's table

The `cmp` part first read a JSON copy of #378's table that I had planned to type by hand. It now parses the six rows of
`omega7_weight8.md` directly (CMP0 checks that all six are found), so no number of #378 is retyped. Code commit 77178b0 on
`wip/i413-review-378` (the engine, checks and mutations are those of f9a2075; only `part_cmp`'s table read changed).
`omega7_weight8_review.py` here is a copy of that commit's file.

## Real reading

Runs, in the order declared (all `nice -n 10`, `~/Source/negative-mass/.venv/bin/python`, the coordinator's Mac under load):

| run | command | checks | FAIL | exit |
|---|---|---|---|---|
| 1 | `--part=tab,alg,alg6,id,plant,plant7` | 50 | 0 | 0 |
| 2 | `--part=masters,quad` | 18 | 0 | 0 |
| 3 | `--part=cmp` | 19 | 0 | 0 |

Output of record: `omega7_weight8_review_output.txt`. `first_look/` holds two earlier runs of the same code on the same masters
(`masters_with_planted_run.txt`: 61 checks, 0 FAIL; `masters_quad.txt`: 18 checks, 0 FAIL), made before the table above was
declared as runs of record; they gave the same values.

The six masters, route A = route B exactly, imaginary and parity-odd parts zero, equal #378's table exactly (24 of 24 rationals;
`omega7_weight8.md` sha256 116a39119d75aff292be7b6ebc79c9abef852c24442e6d6789de7cd75d47ade3). The comparison was made after the
derivation, but not blind (see the disclosure above).

| master | c1 (pi^8) | c2 (pi^2 zeta3^2) | c3 (zeta3 zeta5) | c4 (zeta(5,3)) | #378 | quadrature - closed form |
|---|---|---|---|---|---|---|
| `<lt^2 th C P12>` | 12049/54432000 | -15/64 | 17/16 | -41/80 | agree | 9.15e-28 |
| `<lt^3 C K2>` | -21821/7257600 | 27/64 | 285/16 | 81/16 | agree | 5.42e-28 |
| `<lt^3 th^3 C>` | -587/483840 | 9/16 | 9/4 | 9/4 | agree | 4.05e-27 |
| `<lt^4 th K2>` | -42937/18144000 | 15/32 | 141/8 | 81/20 | agree | 8.32e-20 |
| `<lt^5 D3>` | -19337/1814400 | 55/32 | 465/16 | 27/4 | agree | 5.23e-18 |
| `<lt^5 th C>` | -57803/7257600 | 15/8 | 75/2 | 27/4 | agree | 2.15e-26 |

Mutations on the real masters, `omega7_weight8_review_mutations_output.txt` (13 runs; exit 1 = a check fired):

| mutation | parts | checks / FAIL | rows that fire |
|---|---|---|---|
| `compare_perturb` | cmp | 19 / 1 | CMP `<lt^3 th^3 C>` (mine c3 = 9/4, perturbed #378 = 2251/1000) |
| `table_z53` | masters,quad | 18 / 11 | M-AB x5, M-Q x6 |
| `dual_noswap` | masters,quad | 1 / 1 | CRASH-masters (no value for a word) |
| `stuffle_diag` | masters,quad | 18 / 11 | M-AB x5, M-Q x6 |
| `shuffle_drop` | masters,quad | 18 / 6 | M-AB x4, M-Q x2 |
| `en_shift` | masters,quad | 18 / 11 | M-AB x5, M-Q x6 |
| `G_coef` | masters,quad | 18 / 11 | M-AB x5, M-Q x6 |
| `sign_sum` | masters,quad | 18 / 11 | M-AB x5, M-Q x6 |
| `theta_phase` | masters,quad | 18 / 10 | M-AB x5, M-Q x5 |
| `conjS_sign` | masters,quad | 18 / 2 | M-AB, M-Q |
| `conjLi3_sign` | masters,quad | 18 / 0 | none (blind spot, as in the development run: ID and PL-CONJ catch it) |
| `K2_third` | masters,quad | 18 / 4 | M-AB x2, M-Q x2 |
| `half_factor` | masters,quad | 18 / 6 | M-Q x6 (routes A and B share the factor; PL7 fixes it) |

The README declared six real-data mutations (table_z53, sign_sum, G_coef, conjS_sign, K2_third, half_factor); I ran all twelve
plus `compare_perturb`. Every one fires except `conjLi3_sign`, which was declared blind on the real masters.

Discrepancies: none in the values. No control fired on real data.
