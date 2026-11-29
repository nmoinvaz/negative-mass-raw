# I376-rpi5: #349's product O₊O₋ near η = 0, recomputed with #347's independent pair

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i376-*`. Issue https://github.com/nmoinvaz/negative-mass/issues/376 . Worktree
`~/Source/negative-mass-i376`, branch `wip/i376-product-eta0`, script `notes/warp/conical_closure_eta0_ind.py` frozen at
commit 9880c35 (sha256 f7bdc762d41f23eddb171438ed4d3029573808099679c35210643eb5b42828f7) before the runs of record;
`conical_closure_ind.py` (#347) unedited, sha256 8c8a3bbf14caf399bac1687c528abb2f7cca9de3d160fb1e11bc564edf439cf4.
Python 3.14.10, sympy 1.14.0, mpmath 1.3.0.

## 0. Order of events, stated plainly

1. I read the issue, #349's note `conical_closure_eta0.md` and its output of record `conical_closure_eta0_output.txt`
   (branch `wip/i349-closure-eta0`, a8099d6; copy in `dev/e349_output_a8099d6.txt`, same sha256 as the branch file),
   #347's note and script, and `conical_global.md` §1–2 (#167's N). I did **not** open `conical_closure_eta0.py`
   (#349's Taylor recursion and series class) and I never opened or ran #172's `conical_closure.py` (`pair`, `EB`).
2. I wrote the code and ran it in development (`dev/`). **The leading coefficients came out as the issue states before
   this README existed**: `dev/full0_no_controls.log`, 13 of 13 checks pass, exact equality with #349's printed O₊, O₋,
   h, S11 at both required points and at three more. The criteria below are the issue's, plus checks I added. No
   criterion was changed after a number was seen; the comparison ranges are the ranges #349 prints. K = 12 was chosen so
   that h reaches η¹² (the last order #349 prints); Kdir = 8 for `direct` from the cost of building the explicit function.
3. Development runs of every control (`dev/mut/`, 14 of 14) computed the effects declared in section 5. The declared
   sets are the measured sets, copied. The table edit that wrote them into the script is the only change between the
   development run of section 2 and the frozen script.
4. This README is committed to negative-mass-raw before the first run of record. Then: run_01 (planted checks), the post
   of its result, the post "criteria declared", run_02 (all checks, then all controls).

## 1. What is computed

Metric ds² = −dt² + (dx + u dt)² + dρ² + ρ²dφ², u = F(x/ρ), η = x/ρ, coordinates (t, x, ρ). Where det R₃ = 0, the
block is R = (k m + m k)/4 for two covectors, normalized by k_ρ = m_ρ = u_ρ; ρ³O₊ and ρ³O₋ are the dt ∧ dx ∧ dρ
coefficients of k ∧ dk and m ∧ dm, evaluated at ρ = 1, x = η. The family is #349's analytic one: F(0) = f, F′(0) = g,
F ⊂ ℚ[[η]] from N = 0 (f ∉ {0, ±1}, g ≠ 0). The product ρ⁶O₊O₋ is invariant under k → λk, m → m/λ.

Own code (`conical_closure_eta0_ind.py`):

- **Taylor jets.** Order j of N = 8 det R₃ at ρ = 1, as a series in η, is linear in a_{j+2}; solved from the values at
  three trial values (linearity asserted). N itself is the determinant of #347's Ricci block, not #167's typed formula;
  `own_n` shows the two equal as polynomials.
- **Series layer.** #347's `Ser` with the first label of a key read as the power of η, d/dη = n ηⁿ⁻¹ (known order drops
  by 1), the block entries from #347's `block_polys` and `jets_rho1` evaluated on series.
- **Pair.** Roots of R_xx + 2R_xρ s + R_ρρ s² = 0 on l = (0, 1, s), κ = R l scaled to κ_ρ = u_ρ. The root without
  cancellation at η = 0 from the numerator −R_xρ ± √Δ of lower η-power, the other by Vieta (R_xx/R_ρρ). Δ is a perfect
  square: (fg/2)² + … .
- **Frobenius coefficient.** #347's `frob_rho1` with d/dη as the derivation.
- **Direct path.** #347's `direct_functions`: sympy differentiation in (x, ρ) of the explicit truncated function, mpmath
  at 100 digits, at η = 1e-2 and 1e-4. Remainder-ratio test: ratio < 10^(−2(prec−1))/10.

## 2. Shared, and not shared

Shared with #349: the metric; the normalization k_ρ = m_ρ = u_ρ; the family and the cubic N = 0 (conceptually: both
come from det R₃); sympy.

Shared with #347 (imported read-only, unedited): the Ricci tensor, `block_polys`, `jets_rho1`, `frob_rho1`, `frob_xy`,
`pencil_sym`, `Ser`, `direct_functions` and its four guard checks (`ricci`, `conical`, `homog`, `planted_bessel`).
**Not shared with #349**: its `pair`, `EB`, `printed_block`, `Ts`, Taylor recursion, `hats`. That is the independence
the issue asks for. Not shared between my two paths: the series path and `direct` share only #347's Ricci block.

Typed targets, never inputs: #349's printed series of O₊, O₋, h, S11 (excerpt `TARGETS_349` in the script, verbatim
from its output at a8099d6, 90 lines), #167's N (`typed_n_expr`). #349 does not print the product. Its η² term
16g⁴(f² + 1) is the issue's; the η³ and higher terms below are derived here from #349's printed O± by a Cauchy product.

## 3. Criteria

The comparisons with #349 are exact rational equalities with no tolerance, so the issue's 1e-12 is met if and only if
equality holds. `direct` is numerical, with the stated remainder bound.

| check | passes if |
|---|---|
| `ricci_guard`, `conical_guard`, `homog_guard`, `planted_bessel_guard` | #347's four checks of the code used here pass |
| `planted_eta` | through the eta-series path (`deta_z`, `pair_eta`, `frob_rho1`), with hand-typed expectations: two closed pairs a(1, ψ′, ψ − ηψ′) give O = 0 through ≥ η⁸; κ = b(1, χ′, χ − ηχ′ + δ), b = 1/η + 2, χ = 2η + η³, δ = η² − 3η³ gives ρ³O = 2/η − 1 − 28η − 36η²; a planted block R = (km + mk)/4 gives back the pair and (O_k, O_m) = (0, −4/η + 12η), Δ = 4 + … |
| `own_n` | 8 det R₃(ρ = 1) equals #167's typed N exactly; N(η = 0) = 2F′²(F² − 1)(FF″ + F′²) |
| `taylor` | at (2,1), (1/2,1/3) and 3 more points: a₂ = −g²/(2f), slope of a_{j+2} = 2g²f(f² − 1)(j + 2)(j + 1), N(F) = 0 and the typed N(F) = 0 and the determinant of the six entries 0 through η¹⁰ |
| `pair` | Δ = (gf/2)² + …, √Δ = \|gf\|/2 + …; (km + mk)/4 rebuilds the six entries through ≥ η⁸; O₋ starts at η⁻¹ and O₊ at η³ |
| `obstruction` | at (2,1) and (1/2,1/3): O₊ η³…η⁸, O₋ η⁻¹…η⁸, h η²…η¹², S11 η⁻²…η⁸ equal #349's printed coefficients exactly; ρ⁶O₊O₋ η²…η⁷ equals the Cauchy product of the printed O±; its η² coefficient is 16g⁴(f² + 1) and its η³ coefficient 8g⁵(9 − 22f² − 7f⁴)/(f(f² − 1)) |
| `points` | the same at (−3, 1/2), (3, −2), (5/4, 7/3) |
| `product` | symbolically in ℚ(f, g), from the printed O±: η² = 16g⁴(f² + 1) and η³ as above; η⁴…η⁷ printed |
| `truncation` | K = 12 and K = 15 agree on every common known coefficient of O₋, O₊, the product; the known order grows by 3 |
| `direct` | (2,1), K = 8: the remainders of the series for O₋, O₊ and the product against the explicit function fall like η^prec (ratio bound above) |

## 4. A failure is a result

If a check fails on real data, the run stops being a confirmation and the result is the disagreement. Nothing is relaxed.

## 5. Controls (`--mutate=NAME`), with the effects computed in `dev/mut/` before they were declared

The control passes when exactly the declared checks fail.

| NAME | the change | checks that fail |
|---|---|---|
| `ric-gamma` | sign of the last quadratic Christoffel term in #347's Ricci | ricci_guard, conical_guard, planted_bessel_guard, own_n, taylor, pair, obstruction, points, truncation, direct (7 of the 10 by an exception: the jet solver asserts that N is not linear in a₂; `planted_eta` does not use the Ricci tensor and passes) |
| `jets-urr` | u_ρρ chain rule with the wrong sign (#347's) | conical_guard, homog_guard, own_n, taylor, obstruction, points, direct |
| `frob-rho` | the factor η dropped from ∂_ρ in the Frobenius coefficient (#347's) | homog_guard, planted_eta, pair, obstruction, points, direct |
| `dir-norm` | the direct path normalized by 2u_ρ (#347's) | direct |
| `typed-n` | #167's typed N with 7 in place of 6 in a₂ | own_n, taylor |
| `plant-pass` | the closed planted pair spoiled by k_x + η | planted_eta |
| `plant-fail` | the planted δ replaced by 0 (expectation stays typed by hand) | planted_eta |
| `pair-vieta` | the small root as the product of the dominant root and R_xx/R_ρρ | planted_eta, pair, obstruction, points, direct |
| `norm2` | κ_ρ = 2u_ρ in the pair | planted_eta, pair, obstruction, points, direct |
| `jets-a2` | a₂ doubled (the factor 1/2 of F″(0)/2 forgotten) | taylor, pair, obstruction, points |
| `jets-a3` | a₃ + 1 | taylor, pair, obstruction, points |
| `jets-a6` | a₆ + 1 | taylor, pair, obstruction, points |
| `tgt-sign` | the typed η⁰ coefficient of #349's printed O₋ with the opposite sign | obstruction, points |
| `deta-prec` | d/dη keeps the known order of its argument | taylor, pair, truncation |

Remarks on the declared sets. The three `jets-*` controls do not fail `direct`: the explicit function is built from the
mutated jets, so only the checks that test N = 0 or the printed targets can see them. The mutations act at orders
a₂, a₃, a₆, and each is seen by `obstruction` at the printed coefficients. `deta-prec` is not seen by `obstruction`: at
K = 12 the orders it over-claims lie beyond the compared range.

## 6. Files

- `launch_record.sh N [args]`: runs the frozen script, never overwrites `logs/run_N.log`; writes `.sha`, `.time`, `.err`,
  `.rc`; controls' logs in `logs/ctl_N/`.
- `dev/`: development scaffolding (`d1`–`d4`), the full no-controls development run, the 14 control runs, #349's output.
- `logs/`: runs of record.

## 7. Addendum before run_03: a check without a control

Found while writing the note, after run_01 and run_02. `product` reads the typed series directly, not through `tval`,
so `tgt-sign` does not reach it and no control fired it. Run_02 (script 9880c35): 13 of 13 checks and 14 of 14
controls as declared, with `product` in none of the 14 declared sets. The project rule is that every check can fail.

Added the control `tgt-prod`: the typed η³ coefficient of #349's printed ρ³O₊ with the opposite sign inside `product`.
Effect computed before it was declared: `dev/mut_tgt_prod_product.log` (`--only=product`) and
`dev/mut_tgt_prod_all.log` (all 13 checks): exactly `product` fails (η² = −16g⁴(f² + 1), η³ changed). The declared set
is that measured set. The script diff, commit b2e294a (sha256
1009f0fae4652b37cd37de116c0a409395b6806d2c6e5f2fb7529432f09950fa), is the MUTATIONS entry and two lines in `product`;
nothing else changed. No criterion changed.

Run_01 and run_02 stay in `logs/` as the runs of the script at 9880c35. Run_03 (all 13 checks, then 15 controls) from
b2e294a is the run of record that the note quotes.
