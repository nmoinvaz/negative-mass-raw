# I476-negative-mass-sprite4: a second reduction of G_k (k = 4 … 9) to u-free monomials, with its checks and controls

Machine: `sprite4` (a Fly sprite, 8 cores, nice 10, at most 4 processes). Issue: https://github.com/nmoinvaz/negative-mass/issues/476
Worktree `~/w476` (negative-mass main at 7d2d627). Files written: `notes/wormhole_largeD/review_g9_476.py`, `review_g9_476_output.txt`,
`review_g9_476.md`; raw files in this folder.

## What was read before the runs, and what was not

Read: `AGENTS.md`, `README.md` (order equations E0, the closed forms of Omega_0 … Omega_5), `omega6.md` (Omega_6),
`omega6_reduction.md` (#316, the method), `omega6_masters.md`, `identity_review.md` (#264: Lemma L, Lemma Y, E4, E2W, E5, the finite-part
calculus), `omega7_weight8.md` (#378), `omega7_g9.md` (#379) and the head of `omega7_g9_followups.md`.
**Seen before the first run, so not blind:** #379's statement that the final form has 76 monomials after 190 integrations by parts, that
the generators beyond #316's are D4, N3, NL, MX, the ten monomials of its layer-A table (#439), and the value of Omega_7 (25545344.6053984298647437…)
that `omega7_g9.md` quotes (it is the reference of check K9). #315's closed form of f_8 was seen in a `grep` line of `omega7.md`
before the run; no coefficient of it enters the code.
**Not opened before my reduction and its coefficients were written down:** `order9_reduce*.py`, `omega7_g9*.py`, `order8_reduce*.py`.
The code shares nothing with them: the ring, the derivation, the integrator, the series at both ends and the numerics are written here.

## Method (one code path for every order k)

E1 at order k, then Lemma L and Lemma Y level by level down to m = 4, with the primitives found by integration by parts in the ring
(lt, theta, C, D3, K2, K3, N2, N3, D4, u^±1, plus generators the integrator creates when it meets a non-exact u-free monomial).
Y_0..Y_3, L_0..L_3 are then built by the same integrator from the order equations, substituted, and the Laurent polynomial in u is reduced by
finite-part integrations by parts. The boundary terms come from series at both ends; the masters are evaluated by series at both ends
(no quadrature) and G_k(Omega_{k-2}) is solved; Omega_{k-1} must drop out and the slope must be -4 pi.

## Criteria (declared before the runs of record)

Every check below can fail; each has a mutation that must fire it. A check "fires" when it reports FAIL and the script exits 1.

| id | check | bar |
|---|---|---|
| OM1 | Omega_0 … Omega_6 closed forms (transcribed from README.md and omega6.md) against the digits those notes print | 15 digits or the printed length |
| NT1 | generator end values and two masters of the series tables against closed forms and `mp.quad` (K2, K3, N2, D3, C, <lt^4>, <lt^2 C>) | 35 digits |
| DERN | the ring's derivation table against the numeric derivative of the numeric generators at theta = 0.6 | 30 digits |
| E1_k, L_m, Y_m | each step is an exact identity in the differential ring (old integrand - new integrand = d(boundary expression)) | exact |
| BND | each primitive P (times 1/u) and W has the right order at both ends (P/u = O(theta), W = O(1/theta) at 0; both O(x) at pi/2) | exact |
| PL264 | the W_4 (k = 6) and P_4 (k = 7) found by the integrator equal #264's printed formulas | exact |
| PLANT_INT | planted integrator test: the integrator applied to d(F0) for ten weight-6 elements F0 returns F0 (up to a constant) | exact |
| LEFT | after level 4 only Y_0..Y_3 and L_0..L_3 remain | exact |
| RD2 | integrand = d(sum of primitives) + I_final, exact in the ring | exact |
| RD2N | the same identity at theta = 0.6 with numeric generators and a numeric derivative (independent of the ring's derivation table) | 25 digits |
| OCANCEL_k | the coefficient of Omega_{k-1} in G_k is 0 | 1e-35 |
| SLOPE_k | dG_k/dOmega_{k-2} = -4 pi | 30 digits |
| PLANT_k | k = 4 … 8: the Omega_{k-2} solved from G_k equals the closed form (these are planted truths of #26, #208, #220, #263, #282; k = 7 is the weight-6 case) | 35 digits |
| K9 | k = 9: Omega_7 equals the value quoted in omega7_g9.md | 35 digits |

## Controls (mutations), declared before the runs of record

| mutation | what is broken | must fire at least |
|---|---|---|
| `alpha7` | the weight of L_7 in the L rule gets +1 | L7 (orders k >= 8) |
| `beta5` | the weight of Y_5 in the Y rule gets +1 | Y5 (orders k >= 6) |
| `e1_sign` | the sign of 2 L_{k-1} in E1 | E1_k |
| `ibp_coeff` | one recorded integration-by-parts primitive carries a changed coefficient | RD2 and PLANT_k, K9 |
| `om3` | the coefficient of pi^4 in Omega_3 is changed | OM1, PLANT_k (k >= 6), K9 |
| `cm_sign` | the sign of the S-term of c_m | PLANT_k, K9 |
| `der_C` | C' = lt instead of 2 lt in the ring | DERN, PLANT_k, K9 |
| `w_const` | W is not shifted to W(pi/2) = 0 | BND, PLANT_k |
| `num_c` | the numeric table uses C' = lt (the series, not the ring) | NT1, DERN |

Any further check that fires under a mutation is listed with its cause in the report.

## Amendment A1 (after the first control run, before the runs of record)

The first run of the nine controls (`dev_ctl1/`, all nine exit 1, nominal exit 0, 97 of 97) showed two declared sets wrong:

- `alpha7` and `beta5` as first coded added 1 to the weight itself, so the step's own identity (old - new = d(boundary)) held for the
  wrong weight and stayed silent, exactly as #316's `l7_alpha` was silent; they fired only LEFT and an error further down. A weight
  changed consistently cannot be seen by the step's own identity, only by the end result. The two controls are redefined: the
  primitive (P or W) is computed from the weight plus 1 while the step uses the true weight, which the identity must catch (L7, Y5);
  the end result must then also fail (SLOPE, PLANT_k, K9).
- A check that raised an error inside `run_chain` lost the checks printed before it (`e1_sign` showed ERR_k but not E1_k). Checks are now
  recorded as they happen.
- `dev_ctl1/` also shows what fired for the other seven: `ibp_coeff` RD2 and RD2N at every k but **not** PLANT_k or K9, because the
  primitive it changed (the middle one of the record) has a zero boundary term, so the numbers did not move; the mutation now changes the
  first primitive whose boundary term is not zero. `om3` fired OM1_3 and PLANT_5 … 8, K9; `cm_sign` PL264 and PLANT_4 … 8, K9; `der_C`
  DERN, PL264, RD2N, PLANT_5 … 8, K9; `w_const` BND at k = 7, 8, 9; `num_c` NT1, DERN, RD2N, PLANT_5 … 8, K9; `e1_sign` PL264 and an error
  at every k.

Amended declared sets (must fire at least; the rest is reported): `alpha7` L7 and K9; `beta5` Y5 and K9; `e1_sign` E1_k; `ibp_coeff` RD2, K9;
`om3` OM1_3, PLANT_k (k >= 5), K9; `cm_sign` PLANT_k, K9; `der_C` DERN, K9; `w_const` BND; `num_c` NT1, DERN.
(`om3` also fires PLANT_5 because k = 5 uses Omega_0..Omega_2 closed and Omega_3 as the unknown, whose root is compared with the mutated closed form.)

## Amendment A2 (after the comparison with #379, before the runs of record)

Written after `omega7_g9_red.BC` had been run (`--dump379`, 190 integrations by parts, 76 monomials, as #379 says) and after a development
comparison. The order of events, so that the added checks are not mistaken for declared ones:

1. My reduction and its coefficients (raw `I_final_k9.txt` of the nominal run, 97 of 97) existed before #379's code was imported.
2. The first comparison in #379's basis (G0 = K2 C - 2 NL, G1 + 8 G2 = 2 th C^2 - MX, which I worked out from NL' = lt K2 and
   MX' = 2 C^2 - lt^4 in `omega7_g9_ibp._der_table` and from the fact that G1 and G2 enter my I_final only as G1 + 8 G2) differed in 13 of 85
   monomials, **all** in the symbols of end values (my Jk2, Jk3, J1, J2; their Jmx), e.g. `lt*th*D3`: -65536 Jk2 + 8192 pi^3/3.
3. The comparison then evaluates those end values at closed forms, which `ENDVAL` checks against the numeric tables: K2(pi/2) = pi^3/24 (NT1),
   K3(pi/2) = -3 pi zeta(3)/4, <lt^4> = 19 pi^5/480, <th lt C> = -pi^5/1440, MX(pi/2) = -8 G2 - G1 = -49 pi^5/1440. After that 0 of 76 differ.
   The closed forms of step 3 were chosen after seeing step 2; they are checked to 44 digits, not derived here.

New checks, not in the declared table above: `SLOPE_X` (w enters only the monomial 1, with coefficient -8, and not the boundary sum: exact slope
-8 <1> = -4 pi), `BSUM0` (the sum of the boundary terms of the integrations by parts is 0 numerically, below 1e-28), `ENDVAL` (4 end values),
`CMP379` (the comparison, run with `--compare379=theirs_If.json`), `K9b` (Omega_7 against the 576-decimal value of #315's grids printed in `order9_output.txt`, bar 40 digits; it
fires for `om3`, `cm_sign`, `alpha7`, `beta5`, `der_C`, `num_c` by the same route as K9).
Predicted sets for the new checks, written before their control runs: `SLOPE_X` fires for `alpha7` (seen in a development run); `ENDVAL` for
`num_c`; `BSUM0` for `ibp_coeff`; `CMP379` for `alpha7`, `beta5`, `om3`, `cm_sign`, `der_C`, and not for `ibp_coeff` and `num_c` (they change the boundary sum
and the numbers, not I_final); `e1_sign` raises an error before the comparison.

## Files

| file | what |
|---|---|
| `run_nominal.log`, `stdout_nominal.txt`, `exit_nominal.txt` | the nominal run of record (115 of 115, exit 0, comparison with #379 included) |
| `stdout_<m>.txt`, `exit_<m>.txt`, `run_<m>.log`, `ctl_summary.txt` | the nine controls of record (`alpha7 beta5 e1_sign ibp_coeff om3 cm_sign der_C w_const num_c`), all exit 1 |
| `I_final_k9.txt` (and `I_final_k9_<m>.txt`) | the coefficient of every u-free monomial of I_final of G_9 (exact, in ln 2, pi, zeta values, Omega_7 = w, Omega_8 = o and the end values), and the boundary sum |
| `theirs_If.json`, `stdout_dump379.txt`, `exit_dump379.txt` | #379's I_final (76 monomials, 190 integrations by parts) dumped by `review_g9_476.py --dump379=` after my coefficients existed |
| `dev_ctl1/` | the first control run (A1) |
| `dev_ctl2/` | the second control run, before the end values and the comparison existed in the script (A2) |
| `dev_ctl3/` | the third run, which crashed `cm_sign` and `der_C` inside the comparison (fixed: the comparison reports CMP379 failed) |

Commands (from `notes/wormhole_largeD`, `~/venv/bin/python`, `nice -n 10`):

    python review_g9_476.py --dump379=<raw>/theirs_If.json                       # 3 min, exit 0
    python review_g9_476.py --compare379=<raw>/theirs_If.json --raw=<raw>        # 12 s, exit 0
    python review_g9_476.py --mutate=NAME --compare379=<raw>/theirs_If.json --raw=<raw>   # 9 controls, exit 1 each
