# I475-mac: all 124 weight-8 masters of #378 recomputed with #413's engine, then compared with #378's closed forms

Machine: the coordinator's Mac (Apple M5, shared and loaded), runner `negative-mass-mac-i475-me`, started 2026-11-29.
Issue: https://github.com/nmoinvaz/negative-mass/issues/475
Code: `notes/wormhole_largeD/omega7_weight8_review.py` on branch `wip/i475-weight8-all` of `nmoinvaz/negative-mass`
(base: main at a4f6127, the merge of #413). Python is `~/Source/negative-mass/.venv/bin/python` (mpmath 40 digits). Run from
`notes/wormhole_largeD` with `python -I`.

This README is written and pushed before any value of #378's table is read. Everything below the line "Real reading" is filled in
after the runs.

## What is asked

For each of the 124 weight-8 entries of `I378-mac/table_270.json`: the closed form `<m> = int_0^{pi/2} m dth = pi * (c1 pi^8 +
c2 pi^2 z3^2 + c3 z3 z5 + c4 z(5,3))` from #413's engine (`coef8`), equal to #378's exactly, or the entry named with both forms.
Planted truth first (the five weight-7 masters of #377, both routes), a perturbed comparison that fires, the count of entries
carrying zeta(5,3) against 98, and a spot quadrature of 10 entries drawn with a declared seed at >= 25 digits.
Order of work (t2x, 2026-11-29): stage 1 = the 43 entries that use only lt, th, C, D3, K2, P12; stage 2 = the 17 masters of
`I439-mac/contrib_B.csv` (10 already in stage 1, 7 new); stage 3 = the other 74. After each stage: commit, push the branch and RAW,
post the stage's agree/differ count on #475.

## What I read, and what I saw before the first run (the exposures)

Generator definitions only (t2x's instruction of 2026-11-29: read the lines that define or evaluate each generator, nothing of the
relation system, the solver, the MZV module or any table value; record the lines):

- `notes/wormhole_largeD/order9_reduce_num.py` lines 1-95: the docstring (1-11), `NIELSEN` and `NIEL_FUNCS` (27-28), `eta` (36-37),
  `nielsen_one` (40-42), `_nielsen_x` (60-64), `direct_K2` (67-68), `direct_gens` (71-90), the first line of `direct_holo_s` (93-95).
  The definitions adopted from them: `A_n + i B_n = Li_n(-e^{2 i th}) = clcos(n,a) - i clsin(n,a)`, `a = pi - 2 th`;
  `C = clsin(2,a)`; `D3 = A_3 + eta(3)`; `G4 = B_4 + 2 eta(3) th`; `G5 = A_5 + eta(5)`; `G6 = B_6`; `G7 = A_7 + eta(7)`;
  `K2 = int_0^th lt^2`; `S_{n,p}(x) = (-1)^(n+p-1)/((n-1)! p!) int_0^1 ln^(n-1)(t) ln^p(1 - x t) dt/t`; `P_np = Re S_{n,p}`,
  `Q_np = Im S_{n,p}`, `eta(n) = (1 - 2^(1-n)) zeta(n)`.
- `notes/wormhole_largeD/order8_reduce_mvr.py` line 28, seen in a grep output before I knew it was not a definition: the weight-4
  relation `K3 = -3 Q13 + 3/2 th^2 C - 3/2 th D3 + 3/4 G4`. Not used anywhere in the code, and not a weight-8 value.
- `I378-mac/README.md` lines 1-30 (notation and the generator list).

Seen by accident (cannot be undone; the entries are named so that they can be discounted):

- Four rows of #378's table, in a grep of `omega7_g9_followups.md`: `lt^2*C*Q13`, `lt^3*th*Q13`, `lt^2*C*G4`, `lt^3*th*G4`. All four
  are in stage 2. I did not copy, fit or use them; my forms come from the code below, but those four comparisons are not blind.
- #413's note and output (`omega7_weight8_review.md`, `omega7_weight8_review_output.txt`, my own work) show #378's closed forms of
  the six free masters `lt^2*th*C*P12, lt^3*C*K2, lt^3*th^3*C, lt^4*th*K2, lt^5*D3, lt^5*th*C`. They are among the 124, so
  those six comparisons are not blind either.

Read on purpose, names only:

- `I439-mac/contrib_B.csv`, columns 1-2 only (the master names): `lt^4*C^2, lt^3*C*K2, lt^3*th^3*C, lt^2*th^2*C^2, lt^2*C*Q13,
  lt^3*th^2*D3, lt^5*D3, lt^3*th*Q13, lt^2*th*C*D3, lt^2*C*G4, lt^4*P22, lt^4*th*K2, lt^3*th*G4, lt*th*C^3, lt^2*D3^2,
  lt*th*C*P13, lt*th*C*P22`.
- `I378-mac/table_270.json`: the code loads the file (`json.load`) in `weight8_keys` and keeps only the keys; no value is printed or
  used before part `cmp8`. Keys-before-values: the 124 weight-8 keys (weights from my own table of generator weights) and the
  classification below were made from the keys alone.

## Method (what #413's engine does, and the named changes for #475)

`<lt^j th^m H(x)>` over the circle, `x = -e^{2 i th}`, is the coefficient `[b^j eps^m]` of the Beta-integral generating function
`F_H(b, eps)`; the sums are Q-combinations of MZV from #413's own stuffle/shuffle code, reduced with the Data Mine table
`mzvlow.h` (sha256 eb5a2bc8...) and my duality. Every real generator is a polynomial in holomorphic functions of x with
coefficients polynomial in th (route A: through conjugation maps), and where a second route exists it uses no conjugation map for
the Nielsen factor (route B). The result is a master = (1/2) integral over the full circle, divided by pi, in the basis
`(pi^8, pi^2 z3^2, z3 z5, z(5,3))`.

Named changes to #413's engine (t2x approved them on 2026-11-29; "an input loop only" did not reach the generators G4..G7, P/Q):

| id | change |
|---|---|
| C1 | holomorphic variables 4 -> 13: `f, L, Li3, S` plus `Li4, Li5, Li6, Li7, S13, S22, S14, S23, S32` (`HV`, `HW`, `HWORD`, `HSIGN`, `NH`); `integ` reads `NH` exponents |
| C2 | `gen_conj`: conjugation maps of the new variables, derived by integrating `D_{n,p}' = -2 i D_{n-1,p}` in th from `D_{0,p} = (-conj f)^p/p!`, constant at th = pi/2 from `zeta_poly`; `conj_map_ext` = hand-coded maps + derived ones |
| C3 | route A real generators `G4..G7, P_np, Q_np`; route B: `C, D3, G4..G7` from Bernoulli polynomials, one Nielsen factor as Re/Im of its holomorphic function (`entry_forms`) |
| C4 | new parts `id8, plant8, all8, quadall, spot, cmp8`; flags `--stage=1\|2\|3\|all`, `--json=FILE` |
| C5 | new mutations (below) |

The six #413 parts (`tab alg alg6 id plant plant7 masters quad`) are unchanged and rerun as a regression (see below).

Classification from the keys: 43 entries use only the old generators; 98 have at most one Nielsen-type factor (`K2, P12, P13,
Q13, P22, Q22, P14, Q14, P23, Q23, P32, Q32`, counted with multiplicity), so routes A and B both exist; 26 have two or more, so
only route A exists. Their independent checks are PL-CONJ8, ID8 and the quadrature.

## Checks, bars, and what each one can see

| id | what | bar |
|---|---|---|
| (regression) | all #413 checks of parts `tab alg alg6 id plant plant7 masters quad` | every one passes as in #413's run of record |
| KEYS | 270 keys, 124 of weight 8 | equal |
| ID8 conj X | conj of each of the 13 holomorphic variables from `conj_map_ext` against its definition (polylog or Nielsen integral), 3 nodes th = 0.31, 0.77, 1.45, 35 digits | < 1e-27 |
| ID8 A/B X | each real generator (route A, and route B for C, D3, G4..G7) against `numgens_th` (clcos/clsin/Nielsen integral) at the same nodes | < 1e-27 |
| ID8-REG | the generated conj maps of L, Li3, S equal #413's hand-coded maps | exact |
| PL-CONJ8 | `int(lt^j th^k H) = (-1)^k int(lt^j th^k conj H)` for every monomial H of weight <= 8 with a new variable, W = 5..8 | exact |
| E-Z | the imaginary part and the parity-odd part of each entry vanish | exact |
| E-AB | route A = route B, the 98 entries with at most one Nielsen factor | exact |
| PLANT7 | the five weight-7 masters of #377 (both routes), in the #413 run | exact |
| QUAD | each of the 124 entries by quadrature of its own definition, `th = pi/2 - s`, 40 digits, against my closed form | < 1e-25 * max(1, abs) |
| SPOT | 10 entries drawn before the run with `random.Random(475).sample(sorted(weight-8 keys), 10)`; same quadrature, required at >= 25 digits | < 1e-25 * max(1, abs) |
| CMP8 | each entry: my four coefficients equal #378's; entries that differ are listed with both forms | exact |
| CMP8-CTL | the same comparison with one coefficient of my form shifted by 1/1000, in every entry in turn | fires in all 124 |
| CMP8-Z53 | the count of entries with a nonzero zeta(5,3) coefficient, mine and #378's, against 98 | equal to 98 |

The quadrature (`numgens_s`) shares nothing with the engine: it uses mpmath's `clsin, clcos`, `quad` of the Nielsen integral
(split at t = 1/2 with `1 - x t = (1 - x) + x tau` on the upper half), and `K2 = pi^3/24 - int_0^s ln^2(2 sin u) du` for s <= pi/4.
It shares the definitions of the generators (lines read above) and the weight-8 key list.

## Mutations (`--mutate=NAME`), with their development-run effects

Dev runs on my own forms (no value of #378's table involved), all 124 keys:

| name | change | fires (checks, dev run) |
|---|---|---|
| `conjgen_const` | the integration constant of the last step of `gen_conj` doubled | ID8 conj and ID8 A: 19, ID8-REG: 2, PL-CONJ8: 1, E-AB: 27 |
| `conjgen_anti` | the (-1)^j of the integration by parts dropped in the last step | the derivation's own guard raises ("value at pi/2 not real"): CRASH in id8, plant8 and every entry (126) |
| `bern_sign` | sign of the Bernoulli-polynomial part of route B | ID8 B: 6, E-AB: 53 |
| `G5_eta` | 7/8 for 15/16 in G5 (route A) | ID8 A G5: 1, E-AB: 4 |
| `PQ_swap` | P13 and Q13 swapped in route A | ID8 A: 2, E-AB: 12 |
| `half_factor` | full circle for half | QUAD: all entries (7 of 7 in stage 2); routes A and B still agree; seen by the quadrature, CMP8 and PLANT7 only |
| `quad_G4_sign` | sign of the 2 eta(3) th term of G4 in the quadrature | QUAD on the entries with G4 (2 of 7 in stage 2), ID8 A G4 |
| `cmp_perturb8` | one of my coefficients (`lt^2*C*Q13`, the z3 z5 term) + 1/1000 before CMP8 | CMP8 (declared; run in the real stage) |

The #413 mutations (`table_z53, dual_noswap, stuffle_diag, shuffle_drop, en_shift, G_coef, sign_sum, theta_phase, conjS_sign,
K2_third, half_factor, compare_perturb, conjLi3_sign, plant7_perturb`) are kept; their effects are re-run as a regression and
listed under "Real reading". `conjLi3_sign` was a known blind spot of #413's six masters; PL-CONJ and ID catch it.

### The #413 mutations, development-run effects (`--part=id,plant,plant7,masters`, #413's checks on planted data and its six masters)

| name | fires |
|---|---|
| `table_z53` | M-AB x5, PL-CONJ, PL-F, PL-L, PL-Li3 |
| `dual_noswap` | crash in plant, plant7, masters (no value for a word) |
| `stuffle_diag` | M-AB x5, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5 |
| `shuffle_drop` | M-AB x4, PL-CONJ, PL-F, PL7-A, PL7-B x2 |
| `en_shift` | M-AB x5, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5 |
| `G_coef` | M-AB x5, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x4 |
| `sign_sum` | M-AB x5, PL-CONJ, PL-F, PL-L, PL-Li3, PL7-A x5, PL7-B x5 |
| `theta_phase` | M-AB x5, PL-CONJ, PL-F, PL-Li3, PL7-A x4, PL7-B x2 |
| `conjS_sign` | ID x3, M-AB, PL-CONJ, PL7-A |
| `K2_third` | ID, M-AB x2, PL7-A x2 |
| `half_factor` | PL7-A x5, PL7-B x5 |
| `conjLi3_sign` | ID x2, PL-CONJ (fires on planted data, as in #413) |
| `plant7_perturb` | PL7-A, PL7-B, PL7-Q |
| `compare_perturb` | not rerun: it needs #378's note (part `cmp`); the run of record of #413 is unchanged |

Regression of the unchanged #413 parts (`tab alg alg6 id plant plant7 masters quad`, with the 13-variable engine): 68 checks, 0 FAIL,
81 s, the same 68 check ids as in the run of record of #413 (`dev/regression_413_parts.txt`).
Development outputs of the new parts and of every mutation are in `dev/`. The standalone check of the adopted generator definitions
against their derivatives or a direct quadrature at 3 nodes is `dev/gen_defs_check.py` (all within 1e-31); the engine repeats it as ID8.

## Order of the real work

1. Commit this README and `dev/` (done before anything below).
2. `--part=all8 --stage=all --json=forms_all124.json`: my 124 forms, from the keys alone; commit them before any value of the table is
   opened. The format of #378's values is then learned from one entry of weight <= 7, never a weight-8 one.
3. `quadall` and `spot` (no table values), then `cmp8` stage 1, stage 2, stage 3, each followed by commit, push and a comment on #475.

## Real reading

Runs of record are in `real/`. The 124 forms were committed in this repository as `real/forms_all124.json` (sha256
6eb5937d6ac6649b77f4545c4072291a634a041fbade89479f92fe2c0ac5beec, RAW commit 16df9f4e) before any value of #378's table was opened.
The only other runs between the README and the forms were the mutation and regression runs in `dev/`.

| stage | entries | agree | differ | zeta(5,3) in | file |
|---|---|---|---|---|---|
| 1: only lt, th, C, D3, K2, P12 | 43 | 43 | 0 | 36 | `stage1_cmp8_output.txt` |
| 2: contrib_B masters, 7 new (10 were in stage 1) | 7 | 7 | 0 | 7 | `stage2_cmp8_output.txt` |
| 3: the rest | 74 | 74 | 0 | 55 | `stage3_cmp8_output.txt` |
| all | 124 | 124 | 0 | 98 | `omega7_weight8_review_all_output.txt` |

- CMP8: exact equality of the four coefficients for all 124. CMP8-CTL: 496 of 496 (172, 28, 296 by stage). CMP8-Z53: mine 98, #378 98.
  `--mutate=cmp_perturb8` on stage 2 (`stage2_cmp8_mutate_cmp_perturb8_output.txt`): CMP8 fires on `lt^2*C*Q13`, 6 agree, 1 differs.
- ID8 (conj maps and generator forms at 3 nodes) and PL-CONJ8 (83 monomials, 284 identities): all pass (`forms_id8_plant8_all8_output.txt`:
  264 checks, 0 FAIL, including E-Z on 124 entries and E-AB on the 98 with at most one Nielsen factor).
- QUAD of all 124 (`quad_all124_and_spot_output.txt`, 357 checks, 0 FAIL, 630 s): worst 1.5e-29 (`lt^8`), next 3.0e-33 (`lt^6*th^2`), all others
  below 1.4e-34; bar 1e-25. SPOT with seed 475 drew `D3*P23, C*D3*K2, th*G4*P12, lt^3*th^2*D3, lt^2*th^3*K2, lt^4*P13, lt^2*C*G4,
  th*D3*G4, th^4*P22, th^2*C*G4`: worst 2.4e-37 (`lt^4*P13`). The final run in `omega7_weight8_review_all_output.txt` repeats SPOT: 0 FAIL.
- Regression of the unchanged #413 parts: 68 checks, 0 FAIL, the same check ids as #413's run of record. 13 of the 14 #413 mutations
  fire in `id plant plant7 masters` (table above); `compare_perturb` was not rerun.

What was read after the forms were committed (none of it entered a form): the format of #378's values, from entries of weight 0-7
(`1, lt, lt^2, th^2, D3, P12, G5, P14, C*G4, D3^2, G7, lt^7`); the symbol list of the parser; and lines of `I378-mac/README.md` matching the zeta(5,3)
symbol search (lines 97, 122, 125, 127, 150-153), among them #378's statement that the 98 zeta(5,3) coefficients range over -81/10 ... 81/5
with 46 negative and 52 positive, and the planted combination of its control A11. After the comparison I did not change any form.

Notes on the checks: CMP8-CTL shifts the parsed #378 coefficients and compares them with themselves; where an entry agrees that is my form.
`conjgen_anti` fires through the derivation's own guard (the value at pi/2 must be real), as a crash in id8, plant8 and every entry.
`half_factor` and `quad_G4_sign` fire only in QUAD (and PLANT7 for the first).

Not tested here: the rank 63 of 64 of #378's relation system as such (the 124 values it produced agree, which is the test of its
consequences at weight 8), the 146 masters of lower weight, and #379's step from G9 to the masters.

Quoted numbers come from the files named above and from `omega7_weight8_review_all_output.txt` in the repository (`notes/wormhole_largeD`).
