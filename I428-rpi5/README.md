# I428-rpi5: #349's F(0) = ±1 and even families, recomputed with #347's independent pair

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i428-*` (`OOMScoreAdjust=500`). Issue https://github.com/nmoinvaz/negative-mass/issues/428 . Worktree
`~/Source/negative-mass-i428`, branch `wip/i428-closure-eta0-pm1`, script `notes/warp/conical_closure_eta0_ind2.py`
frozen at commit e79bab1 before the runs of record.

| file | sha256 |
|---|---|
| `conical_closure_eta0_ind2.py` (this script) | 63e8a5d609a11f73b2d4c09d05bb4d2db2f5d8edf7425127717aa5329cf86856 |
| `conical_closure_eta0_ind.py` (#376, imported read-only, unedited) | 1009f0fae4652b37cd37de116c0a409395b6806d2c6e5f2fb7529432f09950fa |
| `conical_closure_ind.py` (#347, imported read-only, unedited) | 8c8a3bbf14caf399bac1687c528abb2f7cca9de3d160fb1e11bc564edf439cf4 |

Python 3.14, sympy 1.14, mpmath 1.3.

## 0. Order of events, stated plainly

1. I read the issue, #349's note `conical_closure_eta0.md` and its output of record `conical_closure_eta0_output.txt`
   (branch `wip/i349-closure-eta0`, d8a9313; copy in `dev/e349_output_d8a9313.txt`), #347's note and script, #376's script,
   and `conical_global.md` §2 (the typed facts on the two families). I did **not** open `conical_closure_eta0.py`
   (#349's Taylor recursion and series class) and I never opened or ran #172's `conical_closure.py` (`pair`, `EB`).
2. I wrote the code and ran it in development (`dev/d1.py` … `dev/d6.py`, `dev/ctl/base.log`). The leading coefficients
   came out as the issue states before this README existed: every comparison with #349's printed series was exact
   equality in development. One criterion was changed after a number was seen, and it was changed in development, before
   this README and any run of record: `truncation` first expected the leading coefficient of ρ³O₊ to need a₅ (F(0) = ±1)
   and a₁₀ (even), as the issue and #349's note state, and the measurement says it is known and final from a₃ and a₆.
   The check was rewritten to test the coefficient at #349's m and to report the first m measured here; the
   difference is a discrepancy to report, not one to fix away (section 7). Every other criterion is as first
   written; the comparison ranges are the ranges #349 prints. K = 12 (F(0) = ±1) and K = 14 (even) cover those ranges;
   Kdir = 8 for `direct` from the cost of building the explicit function.
3. Development runs of every control (`dev/ctl/`, one log per mutation, 30 of 30) computed the effects declared in
   section 5. The declared sets are the measured sets, copied (`dev/fill_sets.py`). The table edit that wrote them into the
   script and the four guards on the single-coefficient jets mutations (section 5) are the only changes between the
   development run of section 2 and the frozen script.
4. This README is committed to negative-mass-raw before the first run of record. Then: run_01 (the planted checks and
   the guards, `launch_record.sh 01 --no-controls --only=ricci_guard,conical_guard,homog_guard,planted_bessel_guard,
   planted_eta_guard,own_n,targets,plant_jets,plant_pair`), the post of its result, the post "criteria declared",
   run_02 (`launch_record.sh 02`: all 23 checks, then all 30 controls).

## 1. What is computed

Metric ds² = −dt² + (dx + u dt)² + dρ² + ρ²dφ², u = F(x/ρ), η = x/ρ, coordinates (t, x, ρ). Where det R₃ = 0 the block
is R = (k m + m k)/4 for two covectors, normalized by k_ρ = m_ρ = u_ρ; ρ³O₊ and ρ³O₋ are the dt ∧ dx ∧ dρ coefficients
of k ∧ dk and m ∧ dm, evaluated at ρ = 1, x = η. N = 8 det R₃ is a cubic in F″ (#167). The two families:

- **F(0) = ±1, F′(0) = g** (#349's third family; `pm1` for +1, `pm1m` for −1). Order 0 of N vanishes identically; order j
  is linear in a_{j+1}, with slope 12 j (j + 1) g³ (a_{j+2} does not enter); a₂ = f(1/6 − g²)/2.
- **The even solution**, F = 1 + 2/5 η² − 22/125 η⁴ + 998/10625 η⁶ + …: order 4 of N at F = 1 + Bη² is 64B³(5B − 2), so
  b₁ = 2/5 (the b₁ = 0 branch gives F = 1 + Cη⁴ + Bη⁶ with N = −8192C³η¹⁰ + …, no solution there); a_{2k} is then the
  solution of a linear equation at order 2k + 2.

Own code (`conical_closure_eta0_ind2.py`):

- **Recursions** `jets_pm1` and `jets_even`: order by order, the unknown coefficient is solved from the residual at three
  trial values (linearity asserted, independence from the next coefficient asserted). N is the determinant of #347's
  Ricci block (via #376's `n_ser`), not #167's typed formula; `own_n` shows the two equal as polynomials.
- **Typed targets, never inputs**: #349's printed series of ρ³O₊, ρ³O₋, h = R_ρρ and S11 on the three families (excerpt
  `TARGETS_349`, 113 lines, verbatim from its output at d8a9313, checked against the file by `targets`).

Imported from #376: the series layer around η = 0 (d/dη, the Ricci block on series, `pair_eta`, `frob`), `n_ser`,
`ser_laurent`, `same_through`, #376's planted-pair guard. From #347: the Ricci tensor, `Ser`, the jets, `frob_xy`,
`direct_functions` and its four guard checks.

## 2. Shared, and not shared

Shared with #349: the metric; the normalization k_ρ = m_ρ = u_ρ; the cubic N = 0 (both come from det R₃); sympy.
Shared with #347 and #376 (imported, unedited): the Ricci tensor and everything in the previous list. A fault in #347's
Ricci tensor would show in this check and in #376 alike; `direct` shares only the Ricci block with the series path, and
the guards compare it with sympy differentiation. **Not shared with #349**: its Taylor recursion, `pair`, `EB`, `Ts`,
series class. That is the independence the issue asks for. The recursions of this script are not shared with #376's
(#376's are for f ∉ {0, ±1}).

## 3. Criteria

The comparisons with #349 are exact rational equalities (or exact equalities of elements of ℚ(g)), no tolerance, so the
issue's 1e-12 is met if and only if equality holds. `direct` is numerical (100 digits) with the remainder-ratio bound
of #376.

| check | passes if |
|---|---|
| `ricci_guard`, `conical_guard`, `homog_guard`, `planted_bessel_guard`, `planted_eta_guard` | #347's and #376's checks of the code used pass (Ricci tensor against sympy, chain-rule jets, homogeneous O, planted Bessel and closed pairs) |
| `own_n` | 8 det R₃(ρ = 1) from the Ricci tensor equals #167's typed N exactly |
| `targets` | the typed excerpt of #349's printed series has the recorded sha256, #349's output file has the recorded sha256, and the typed lines equal the lines cut from the file |
| `plant_jets` | planted F (F(0) = 1, F(0) = −1, even) with arbitrary rational coefficients through a₁₂: N(F) = r is a nonzero series; the recursion on N = r returns a₀…a₁₀ equal to the planted coefficients exactly |
| `plant_pair` | planted blocks R = (k m + m k)/4 in the valuation regimes of pm1 and even: the pair is recovered through the stated order, ρ³O₋, ρ³O₊ and √Δ equal the hand-typed closed forms, and the typed O of each planted covector equals sympy differentiation in (x, ρ) |
| `taylor_pm1`, `taylor_pm1m` | at g = 1/3, 2, −3/2 (pm1) and the negatives (pm1m): a₂ = f(1/6 − g²)/2; the slope of a_{j+1} at order j is 12 j (j + 1) g³ for j = 1…11; N(F) = 0, #167's typed N(F) = 0 and the determinant of the six entries 0, each through the order the series layer knows (K − 1) |
| `taylor_even` | the order-4 polynomial in B is 64B³(5B − 2); a₂, a₄, a₆ = 2/5, −22/125, 998/10625; the slope of a_{2k} at order 2k + 2 is 128/125((2k + 2)² + 4) for k = 2…7 (found, not derived); N(F) = 0, typed N, determinant 0 through the known order; the b₁ = 0 branch F = 1 + Cη⁴ + Bη⁶ gives −8192C³η¹⁰ with orders below 10 zero |
| `pair_pm1`, `pair_pm1m`, `pair_even` | Δ = g²/4 + … (pm1, pm1m; even: 16/25 η² + …), √Δ = \|g\|/2 + … (even: 4/5 η + …); (k m + m k)/4 rebuilds the six entries to the known order; ρ³O₋ starts at η⁰ and ρ³O₊ at η² (even: η² and η⁶, even exponents only in O±, h, S11) |
| `obstruction_pm1`, `obstruction_pm1m`, `obstruction_even` | at g = 1/3, 2, −3/2 (pm1), their negatives (pm1m), and on the even series: ρ³O₊, ρ³O₋, h and S11 over the range #349 prints equal #349's printed coefficients, exact rational equality |
| `points_pm1` | the same at the two further values g = 5/4, 7/3 on pm1 |
| `symbolic_g` | with g a symbol (an element of ℚ(g), #347's field generator F): a₂, the slopes, N = 0 and the six-entry determinant, and O±, h, S11 over the printed range equal #349's printed polynomials in g as field elements; pm1 and pm1m |
| `mirror` | from this script's own series: ρ³O± of F(0) = −1 at g equals minus ρ³O± of F(0) = +1 at −g; h and S11 equal |
| `truncation` | the leading coefficients of ρ³O₋ and ρ³O₊ are known and equal to the large-K value at the m #349 prints (3, 5 for pm1, pm1m; 6, 10 for even), and from the first m this script reports them known up to K = 9 (14 for even); K and K + 3 (even: K + 4) agree on every common known coefficient of O₋, O₊, h, S11 and the known order grows by 3 (4) |
| `direct` | pm1 at g = 2, pm1m at g = −2 and the even series, K = 8: the explicit truncated function differentiated in (x, ρ) (#347's `direct_functions`) at 100 digits, at η = 1e-2 and 1e-4; the remainders of the series for O₋ and O₊ against it fall like η^prec (ratio < (1e-2)^(prec−1)/10, the remainder-ratio test of #376) |

## 4. A failure is a result

If a check fails on real data, the run stops being a confirmation and the result is the disagreement. Nothing is
relaxed, no threshold is moved, and no check is changed after its number is seen.

## 5. Controls (`--mutate=NAME`), with the effects computed in `dev/ctl/` before they were declared

The control passes when exactly the declared checks fail.

| NAME | the change | checks that fail |
|---|---|---|
| `ric-gamma` | #347's Ricci tensor with the sign of the last quadratic Christoffel term flipped | ricci_guard, conical_guard, planted_bessel_guard, own_n, plant_jets, taylor_pm1, taylor_pm1m, taylor_even, pair_pm1, pair_pm1m, pair_even, obstruction_pm1, obstruction_pm1m, obstruction_even, points_pm1, symbolic_g, mirror, truncation, direct |
| `jets-urr` | u_rho,rho = (2 eta F' - eta^2 F'')/rho^2 in the chain rule (#347) | conical_guard, homog_guard, own_n, plant_jets, taylor_pm1, taylor_pm1m, taylor_even, pair_even, obstruction_pm1, obstruction_pm1m, obstruction_even, points_pm1, symbolic_g, truncation, direct |
| `frob-rho` | d_rho f = -f - f' (the factor eta dropped) in the rho = 1 evaluation of O (#347) | homog_guard, planted_eta_guard, plant_pair, pair_pm1, pair_pm1m, pair_even, obstruction_pm1, obstruction_pm1m, obstruction_even, points_pm1, symbolic_g, direct |
| `dir-norm` | the direct path normalized by 2 u_rho in place of u_rho (#347) | direct |
| `typed-n` | the typed N of #167 with 7 F^2 F' eta in place of 6 F^2 F' eta in a2 (#376) | own_n, taylor_pm1, taylor_pm1m, taylor_even, symbolic_g |
| `plant-pass` | #376's planted closed pair spoiled: k_x + eta | planted_eta_guard |
| `plant-fail` | #376's planted non-integrable delta replaced by 0 | planted_eta_guard |
| `pair-vieta` | the small root taken as the product of the dominant root and R_xx/R_rho,rho (#376) | planted_eta_guard, plant_pair, pair_pm1, pair_pm1m, pair_even, obstruction_pm1, obstruction_pm1m, obstruction_even, points_pm1, symbolic_g, direct |
| `norm2` | kappa_rho = 2 u_rho in the pair (#376) | planted_eta_guard, plant_pair, pair_pm1, pair_pm1m, pair_even, obstruction_pm1, obstruction_pm1m, obstruction_even, points_pm1, symbolic_g, direct |
| `deta-prec` | d/d eta keeps the known order of its argument in place of lowering it by 1 (#376) | taylor_pm1, taylor_pm1m, pair_pm1, pair_pm1m, symbolic_g, truncation |
| `tgt-typo` | one typed coefficient of #349's printed pm1 O+ (eta^3) with a flipped sign inside the excerpt | targets, obstruction_pm1, points_pm1, symbolic_g |
| `tgt-pm1` | the typed eta^0 coefficient of #349's printed pm1 O- with the opposite sign | obstruction_pm1, points_pm1, symbolic_g |
| `tgt-pm1m` | the typed eta^-1 coefficient of #349's printed pm1m S11 with the opposite sign | obstruction_pm1m, symbolic_g |
| `tgt-even` | the typed eta^6 coefficient of #349's printed even h with the opposite sign | obstruction_even |
| `jets-pm1-solve` | pm1 recursion: at order 2 the slope of order 1 is used | plant_jets, taylor_pm1, taylor_pm1m, pair_pm1, pair_pm1m, obstruction_pm1, obstruction_pm1m, points_pm1, symbolic_g |
| `jets-pm1-a3` | pm1 and pm1m: a_3 + 1 | plant_jets, taylor_pm1, taylor_pm1m, pair_pm1, pair_pm1m, obstruction_pm1, obstruction_pm1m, points_pm1, symbolic_g, mirror |
| `jets-pm1-a5` | pm1 and pm1m: a_5 + 1 | plant_jets, taylor_pm1, taylor_pm1m, pair_pm1, pair_pm1m, obstruction_pm1, obstruction_pm1m, points_pm1, symbolic_g, mirror |
| `jets-pm1m-a4` | pm1m only: a_4 + 1 | plant_jets, taylor_pm1m, pair_pm1m, obstruction_pm1m, symbolic_g, mirror |
| `jets-even-b1` | even: b_1 = 1/2 in place of the root 2/5 of the order-4 cubic | plant_jets, taylor_even, pair_even, obstruction_even |
| `jets-even-solve` | even recursion: at k = 3 the slope of k = 2 is used | plant_jets, taylor_even, pair_even, obstruction_even |
| `jets-even-a6` | even: a_6 + 1 | plant_jets, taylor_even, pair_even, obstruction_even |
| `plantj-src` | the planted source of plant_jets with a stray eta^6 | plant_jets |
| `plantp-pass` | the planted small covector spoiled by a k_x term | plant_pair |
| `plantp-fail` | the planted delta of the big covector changed, the typed O kept | plant_pair |
| `slope-typo` | the typed slope 13 j (j + 1) g^3 in place of 12 j (j + 1) g^3 | taylor_pm1, taylor_pm1m, symbolic_g |
| `even-slope` | the typed even slope 128/125 ((n + 2)^2 + 5) in place of + 4 | taylor_even |
| `even-cubic` | the typed order-4 polynomial 64 B^3 (5 B - 3) in place of (5 B - 2) | taylor_even |
| `even-b0` | the typed b_1 = 0 branch coefficient -8193 C^3 in place of -8192 C^3 | taylor_even |
| `mir-sign` | the mirror expected with O equal in place of O opposite | mirror |
| `trunc-lead` | the order of F at which the leading coefficients are expected known lowered to 2 (pm1) and 4 (even) | truncation |

Remarks on the declared sets.

- Every one of the 23 checks is in at least one declared set (table below), so every check can fail.
- Fired by an exception: `ric-gamma` fires 16 of its 19 checks by an exception (the recursions assert that order 0 of N
  vanishes; `planted_bessel_guard` compares a relational), the other three (`ricci_guard`, `conical_guard`, `own_n`) by a
  false value. `jets-urr` fires 6 of its 15 by an exception (the even recursion asserts one nonzero rational root of the
  order-4 polynomial); the `plant_jets` entry is the same assertion on the planted even case. A crash is a failure of the
  check, as in #376.
- The four `jets-*` mutations of a single coefficient (`jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `jets-even-a6`) change
  the coefficient after the recursion, so N(F) ≠ 0 and the recursion-level and printed-series checks see it. `truncation`
  is not in their sets: it compares runs of the same mutated recursion at different K, and the changed coefficient is
  the same at every K ≥ its index. `mirror` fires on all three F(0) = ±1 ones: it pairs F(0) = −1 at g with F(0) = +1 at −g, that is F → −F
  coefficientwise, so "+1" on a coefficient of both families is not odd under it (`jets-pm1m-a4` changes one family).
- The first dev measurement of those four had `truncation` fire by `KeyError: 3, 5, 4, 6` raised inside the mutation code
  (the K = 2 run of `truncation` has no such coefficient), which is a fire for the wrong reason. The mutations now act
  only when the coefficient exists (`3 in a`, …) and the four were measured again; the first logs are kept in
  `dev/ctl/superseded_keyerror/`. This and the table edit are the only changes between the dev base run
  (`dev/ctl/base.log`, 23 of 23 pass, 258 s) and the frozen script.
- `deta-prec` is not seen by `obstruction_*`: at K = 12 the orders it over-claims lie beyond the compared range; it is seen
  by `taylor_*`, `pair_pm1`, `pair_pm1m`, `symbolic_g` (known orders) and `truncation`.
- `tgt-pm1` and `tgt-pm1m` reach `symbolic_g` as well as `obstruction_*`, because `symbolic_g` reads the typed series; `tgt-even`
  reaches `obstruction_even` only.

The controls that fire each check:

| check | fired by |
|---|---|
| `ricci_guard` | `ric-gamma` |
| `conical_guard` | `ric-gamma`, `jets-urr` |
| `homog_guard` | `jets-urr`, `frob-rho` |
| `planted_bessel_guard` | `ric-gamma` |
| `planted_eta_guard` | `frob-rho`, `plant-pass`, `plant-fail`, `pair-vieta`, `norm2` |
| `own_n` | `ric-gamma`, `jets-urr`, `typed-n` |
| `targets` | `tgt-typo` |
| `plant_jets` | `ric-gamma`, `jets-urr`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `jets-even-b1`, `jets-even-solve`, `jets-even-a6`, `plantj-src` |
| `plant_pair` | `frob-rho`, `pair-vieta`, `norm2`, `plantp-pass`, `plantp-fail` |
| `taylor_pm1` | `ric-gamma`, `jets-urr`, `typed-n`, `deta-prec`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `slope-typo` |
| `taylor_pm1m` | `ric-gamma`, `jets-urr`, `typed-n`, `deta-prec`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `slope-typo` |
| `taylor_even` | `ric-gamma`, `jets-urr`, `typed-n`, `jets-even-b1`, `jets-even-solve`, `jets-even-a6`, `even-slope`, `even-cubic`, `even-b0` |
| `pair_pm1` | `ric-gamma`, `frob-rho`, `pair-vieta`, `norm2`, `deta-prec`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5` |
| `pair_pm1m` | `ric-gamma`, `frob-rho`, `pair-vieta`, `norm2`, `deta-prec`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4` |
| `pair_even` | `ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta`, `norm2`, `jets-even-b1`, `jets-even-solve`, `jets-even-a6` |
| `obstruction_pm1` | `ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta`, `norm2`, `tgt-typo`, `tgt-pm1`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5` |
| `obstruction_pm1m` | `ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta`, `norm2`, `tgt-pm1m`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4` |
| `obstruction_even` | `ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta`, `norm2`, `tgt-even`, `jets-even-b1`, `jets-even-solve`, `jets-even-a6` |
| `points_pm1` | `ric-gamma`, `jets-urr`, `frob-rho`, `pair-vieta`, `norm2`, `tgt-typo`, `tgt-pm1`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5` |
| `symbolic_g` | `ric-gamma`, `jets-urr`, `frob-rho`, `typed-n`, `pair-vieta`, `norm2`, `deta-prec`, `tgt-typo`, `tgt-pm1`, `tgt-pm1m`, `jets-pm1-solve`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `slope-typo` |
| `mirror` | `ric-gamma`, `jets-pm1-a3`, `jets-pm1-a5`, `jets-pm1m-a4`, `mir-sign` |
| `truncation` | `ric-gamma`, `jets-urr`, `deta-prec`, `trunc-lead` |
| `direct` | `ric-gamma`, `jets-urr`, `frob-rho`, `dir-norm`, `pair-vieta`, `norm2` |


## 6. Files

- `launch_record.sh N [args]`: runs the frozen script, never overwrites `logs/run_N.log`; writes `.sha`, `.time`, `.err`,
  `.rc`; the controls' logs in `logs/ctl_N/`.
- `dev/`: development scaffolding (`d1`–`d6`), `gen_targets.py` and `excerpt.txt` (the typed excerpt), #349's output copy,
  `run_ctl.sh` and the control logs in `dev/ctl/`.
- `logs/`: runs of record.

## 7. Discrepancy found in development: #349's minimal order for the leading coefficient of O₊

#349 (note line 47; output lines 373–376) says the leading coefficient of ρ³O₊ is first known and final at m = 5
(F(0) = ±1) and m = 10 (even), where m is the order of F in the run; the O₋ leading coefficient at m = 3 and m = 6. The
series layer here reports both leading coefficients known and final from m = 3 and m = 6 (`truncation`; the same value
at every larger m up to 9 and 14, identical in `dev/d5.py`). The check `truncation` therefore tests that the
coefficient is known and equal to the large-K value **at #349's m**, and separately reports the first m at which this
script's series layer calls it known. It does not assert #349's m is minimal. Reading: #349's O₊ minimal order is
conservative (its series class may not see a zero-coefficient dependence), or it defines the order differently; not
decided here. The discrepancy goes in the report and in the notes.
