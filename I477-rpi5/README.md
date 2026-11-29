# I477-rpi5: order of F that O₊'s leading coefficient needs on #349's generic family

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i477-*` (`OOMScoreAdjust=500`). Issue https://github.com/nmoinvaz/negative-mass/issues/477 . Worktree
`~/Source/negative-mass-i477`, branch `wip/i477-generic-order`, script `notes/warp/conical_closure_eta0_ind3.py` frozen at
commit d5c5aee before the runs of record.

| file | sha256 |
|---|---|
| `conical_closure_eta0_ind3.py` (this script) | bdf6863e279dd73c7efc3d9dec4f39618927c22f4007ef0d30ef0878241ef790 |
| `conical_closure_eta0_ind.py` (#376, imported read-only, unedited) | 1009f0fae4652b37cd37de116c0a409395b6806d2c6e5f2fb7529432f09950fa |
| `conical_closure_ind.py` (#347, imported read-only, unedited) | 8c8a3bbf14caf399bac1687c528abb2f7cca9de3d160fb1e11bc564edf439cf4 |

Python 3.14, sympy 1.14, mpmath 1.3.

## 0. Order of events, stated plainly

1. I read the issue, #349's note `conical_closure_eta0.md` (line 47 holds the stated orders), #376's script (`run_point`,
   `taylor_jets`, `eval_block_eta`, `pair_eta`, `frob`, `n_ser`, its checks and `MUTATIONS`), #347's script (`Ser`,
   `direct_functions`, the field `KF`), #428's script and its README (the layout and the control procedure copied here).
   I did **not** open `conical_closure_eta0.py` (#349's Taylor recursion and series class).
2. I wrote six probes (`dev/probe1.py` … `dev/probe6.py`) **before** this README and before the script existed in its
   present form. They fixed the method (free symbols T_j for the coefficients beyond m in #376's layer, field replaced
   in the process) and they measured the answers: the order of O₊ is 4 and of O₋ is 1, the η³ coefficient of O₊ differs
   at m = 3 by 24 g (f²−1)/f (T₄ − a₄), the O₊ valuation is 2 at m = 1, 2, the tail-set law (O₊ η^n on exactly the a_j
   with m < j ≤ n + 1, O₋ η^n on m < j ≤ n + 2), the layer's bookkeeping K = 4 and K = 2, and the explicit-function
   remainder ratio of about 1e-3. The expected values in the script (orders 4 and 1, slope 24 g (f²−1)/f, the law, K = 4
   and 2) are therefore **measured in development, not predicted**; the independent confirmations are the five rational
   points (a separate evaluation of the same series layer), the planted dependences (known answers), the typed leading
   coefficients of #349 and the explicit-function path (`direct_indep`, no series code).
3. A first development run of the 14 checks passed 13 and failed `direct_indep` with a `TypeError` (an integer key in a
   `dict(a, **{...})`), fixed. The 21 controls of that first table were run
   (`dev/ctl_v1/`). Three things came out of them, all before this README and any run of record:
   - `dir-tails-true` was **silent** (all 14 checks passed with the random tails replaced by the true ones): the "live"
     bar of `direct_indep` (remainder at η = 1e-3 above 1e-2) is also met with true tails (0.0153), so it did not test that the
     random a₅ … a₈ enter. **Criterion changed, in development:** the bar is now "the remainder with the random tails is more
     than 5 times the remainder of the same function with the true tails". With the data of the first run (0.341 against 0.0153,
     a factor of 22) the new bar is met; with the mutation it is not (the two are equal). The threshold 5 was chosen after
     seeing the factor 22.
   - `own-slope` (the slope of every order of N off by one inside the recursion) did not finish in 19 minutes (the symbolic
     jets stop being rational-function-small when no cancellation occurs); I stopped that process (pid, not `pkill`) and
     replaced the mutation by one that adds 1 to the *reported* slopes only (recursion unchanged). `dev/ctl_v1/own-slope.killed19min.log`
     holds the partial log.
   - Three controls were added for checks that had no control of their own alone: `typed-a2` (`jets_typed`), `link-a` (`link376`)
     and `pts-full` (`order_points`).
4. All 24 controls and the plain run were then rerun on the script as it is frozen (`dev/ctl/`, one log per mutation, plus
   `base.log`). The declared sets in section 5 are the measured sets, copied into the script by `dev/fill_sets.py`. That
   table edit is the only difference between the script of `dev/ctl/` and the frozen script.
5. This README is committed to negative-mass-raw before the run of record. Then one run, run_01
   (`launch_record.sh 01`: all 14 checks, then all 24 controls, each as a subprocess).

## 1. What is computed

Metric ds² = −dt² + (dx + u dt)² + dρ² + ρ²dφ², u = F(x/ρ), η = x/ρ. Where det R₃ = 0, R = (k m + m k)/4, and ρ³O± are the
dt∧dx∧dρ coefficients of k∧dk and m∧dm with k_ρ = m_ρ = u_ρ, at ρ = 1, x = η. On #349's generic family F(0) = f ∉ {0, ±1},
F'(0) = g, #349 prints ρ³O₊ = −2g³(f²+1)/(f²−1) η³ + … and ρ³O₋ = −8g(f²−1)/η + …, and says the leading coefficient of
O₊ needs F through η⁶ (a₆) and of O₋ through η³ (a₃).

The question: the smallest m such that the leading coefficient computed from F through a_m equals the full one as an
element of ℚ(f, g), with the dependence on a_{m+1} … shown to vanish symbolically.

Method. Replace a_j (j > m) by free symbols T_j and run #376's series layer **unchanged** on
F = a₀ + … + a_m η^m + T_{m+1} η^{m+1} + … + T_K η^K (K = 8). The coefficient field of #347's `Ser` class is replaced
in the process by ℚ(F, C, T₂, …, T₈) (F = f, C = g; no file is edited). The order is the smallest m such that, at every
m' from m to K − 1, the leading coefficient (valuation and element) is T-free and equals the one computed from the true
jets. Done with f, g symbols and at the five rational points `(2, 1)`, `(1/2, 1/3)`, `(−3, 1/2)`, `(3, −2)`, `(5/4, 7/3)`
of #376 (`REQ + EXTRA`). The true jets are the recursion of N = 8 det R₃ = 0, order j linear in a_{j+2}
(slope 2g²f(f²−1)(j+2)(j+1), a₂ = −g²/(2f)); found here from three trial values with linearity asserted.

## 2. Shared, and not shared

Shared with #349: the metric; the normalization k_ρ = m_ρ = u_ρ; the cubic N = 0 (from det R₃); sympy. Not shared with
#349: its Taylor recursion, `pair`, `EB`, series class (its code was not read).

Shared with #376 and #347, imported unedited: the Ricci tensor, `Ser`, `n_ser`, `eval_block_eta`, `pair_eta`, `frob`.
The measurement is **of #376's layer on a different field**; it is not a second implementation of the layer. What is
independent of the layer: the explicit-function path of `direct_indep` (#347's `direct_functions`, which shares only the
Ricci tensor with the series path), the planted dependences (known answers computed from the same code path), the
typed leading coefficients of #349, and the five-point cross-evaluation with #376's own K = 12 run (`link376`,
`order_points`).

## 3. Criteria

All equalities are exact (elements of ℚ(f, g) and rationals); `direct_indep` is numerical (100 digits).

| check | passes if |
|---|---|
| `ricci_guard`, `conical_guard`, `homog_guard`, `planted_bessel_guard`, `planted_eta` | #347's and #376's checks of the code used pass (Ricci tensor against sympy, chain-rule jets, homogeneous O, planted Bessel and closed pairs) |
| `jets_typed` | symbolic (f, g): a₂ = −g²/(2f); the slope of a_{j+2} at order j equals 2g²f(f²−1)(j+2)(j+1) for j ≤ 6; N(F) = 0 through the order the layer knows |
| `link376` | at the five points: own a₀…a₈ equal #376's `taylor_jets` (rationals); the replaced-field run with the full jets equals #376's K = 12 O₊ (η⁰…η⁷) and O₋ (η⁻¹ … known order); the symbolic run evaluated at the point equals them too |
| `planted_order` | the search run on O₊'s η³ coefficient plus λ(a_P − true a_P) returns max(4, P) for (P, λ) = (3, 2/3), (5, 2/3), (7, −5/4), 4 for λ = 0, at the symbolic point and (2, 1); at m = P − 1 the difference from the full value is exactly λ(T_P − a_P) (P ≥ 5) |
| `order_sym` | symbolic: order of O₊ = 4, of O₋ = 1; the full leading coefficients are #349's printed ones (typed); at m = 3 the η³ coefficient minus the full one is exactly 24g(f²−1)/f (T₄ − a₄); the valuation of O₊ at m = 1, 2 is 2 |
| `order_points` | at the five points the same orders; the full leading coefficients equal #376's K = 12 ones; the m = 3 difference is the typed slope (evaluated at the point) × (T₄ − a₄) |
| `order_law` | for m = 1 … 7, every coefficient of O₊ (η³ …) and O₋ (η⁻¹ …) the layer knows depends on exactly the T_j with m < j ≤ n + 1 (O₊ η^n) and m < j ≤ n + 2 (O₋ η^n), and is the full value when that set is empty; symbolic and five points |
| `bookkeeping` | the layer's own known order (`prec` above the valuation, true jets through a_K): O₊ η³ is known from K = 4 and O₋ η⁻¹ from K = 2, at the symbolic point and (2, 1); equal to the orders by free tails |
| `direct_indep` | explicit function at (2, 1), 100 digits, η = 1e-3 and 1e-6, seed 477: F through a₄ with random a₅ … a₈, O₊/η³ → c₃ (the K = 12 value), remainder ratio below 3e-3, remainder at 1e-3 more than 5 times that of the true a₅ … a₈; a₄ + 1/3 gives c₃ + slope/3 (shift seen: far from c₃ at 1e-6) |
| `vs349` | #349's sentence with the stated orders is in its note (typed, in the note's own text); the measured orders (4, 1) are at most the stated ones (6, 3) |

## 4. A failure is a result

If a check fails on real data, the run stops being a confirmation and the result is the disagreement. Nothing is relaxed,
no threshold is moved, and no check is changed after its number is seen (the one change that happened, and when, is in
section 0 item 3).

## 5. Controls (`--mutate=NAME`), with the effects computed in `dev/ctl/` before they were declared

The control passes when exactly the declared checks fail.

| NAME | the change | checks that fail |
|---|---|---|
| `ric-gamma` | own Ricci tensor (#347) with the sign of the last quadratic Christoffel term flipped (#376) | ricci_guard, conical_guard, planted_bessel_guard, jets_typed, link376, planted_order, order_sym, order_points, order_law, bookkeeping, direct_indep, vs349 |
| `jets-urr` | u_rho,rho = (2 eta F' - eta^2 F'')/rho^2 in the chain rule (#347, #376) | conical_guard, homog_guard, direct_indep |
| `frob-rho` | d_rho f = -f - f' (the factor eta dropped) in the rho = 1 evaluation of O (#347, #376) | homog_guard, planted_eta, order_sym, order_points, order_law, bookkeeping |
| `plant-pass` | #376's planted closed pair spoiled: k_x + eta | planted_eta |
| `plant-fail` | #376's planted non-integrable delta replaced by 0 | planted_eta |
| `deta-prec` | d/d eta keeps the known order of its argument in place of lowering it by 1 (#376) | jets_typed, bookkeeping |
| `jets-a3` | a_3 + 1 in #376's own jets, not in this script's | link376, order_points, direct_indep |
| `own-slope` | the slopes this script's jets routine reports with 1 added to each, the recursion unchanged | jets_typed |
| `own-a4` | this script's true a_4 + 1 | jets_typed, link376, order_sym, order_points |
| `tails-off` | the free tails T_j replaced by the true a_j | planted_order, order_sym, order_points, order_law |
| `tails-first` | only the next coefficient a_(m+1) free, the later ones true | order_law |
| `plant-idx` | the planted term reads a_(P+1) in place of a_P | planted_order |
| `min-lenient` | the order search compares only the valuation of the leading coefficient | planted_order, order_sym, order_points |
| `law-shift` | the expected set of O+ coefficients m < j <= n + 2 in place of n + 1 | order_law |
| `typed-lead` | the typed leading coefficient of O+ with the opposite sign | order_sym |
| `typed-slope` | the typed slope 25 g (f^2-1)/f in place of 24 | order_sym, order_points, direct_indep |
| `dir-delta0` | the explicit-function shift of a_4 set to 0, the expected shift kept | direct_indep |
| `dir-tails-true` | the explicit-function case with random a_5..a_8 run with the true a_5..a_8 | direct_indep |
| `typed-a2` | the typed a_2 = +g^2/(2 f) in place of -g^2/(2 f) | jets_typed |
| `link-a` | the comparison of this script's a_3 with #376's offset by 1 | link376 |
| `pts-full` | the comparison of the full leading coefficient of O+ at the five points with #376's offset by 1 | order_points |
| `bk-offset` | the layer's expected known order of O+ eta^3 set to K = 5 in place of 4 | bookkeeping |
| `bound349` | #349's stated order of O+ typed as 3 in place of 6 | vs349 |
| `quote349` | the typed sentence of #349's note with eta^7 in place of eta^6 | vs349 |

Remarks on the declared sets.

- Every one of the 14 checks is in at least one declared set, so every check can fail. Ten checks are also the sole
  target of at least one control (`planted_eta`: `plant-pass`, `plant-fail`; `jets_typed`: `own-slope`, `typed-a2`;
  `link376`: `link-a`; `planted_order`: `plant-idx`; `order_sym`: `typed-lead`; `order_points`: `pts-full`;
  `order_law`: `tails-first`, `law-shift`; `bookkeeping`: `bk-offset`; `direct_indep`: `dir-delta0`, `dir-tails-true`;
  `vs349`: `bound349`, `quote349`).
- Four checks are never alone in a declared set: `ricci_guard`, `conical_guard`, `homog_guard`, `planted_bessel_guard`.
  They are #376's and #347's own checks, delegated unchanged; the mutations that reach them are the three that act inside
  #347's Ricci tensor, chain-rule jets and Frobenius step (`ric-gamma`, `jets-urr`, `frob-rho`). No mutation was written
  that fires only one of them. `ricci_guard` and `planted_bessel_guard` fire only under `ric-gamma`.
- Controls that fail by exception: with `ric-gamma` the Ricci tensor is wrong, so the symbolic recursion's linearity
  assertion ("order 0 of N is not linear in a_2") raises, and the checks that need it fail by `EXCEPTION`, not by a
  false comparison. A failure by exception is a failure; the declared set contains those checks.
- `tails-off` and `tails-first` are the controls of the method: with the tails true (or only the first free) the
  measured "order" drops and the tail-set law changes.
- `min-lenient` (valuation compared, element not) fails `planted_order`, `order_sym` and `order_points` and not
  `order_law`: the law is a per-coefficient statement and does not use the order search.

## 6. Files

- `launch_record.sh N [args]`: runs the frozen script, never overwrites `logs/run_N.log`; writes `.sha`, `.time`, `.err`,
  `.rc`; the controls' logs in `logs/ctl_N/`.
- `dev/`: probes (`probe1`–`probe6`), `run_ctl.sh`, `fill_sets.py`, `ctl_v1/` (the first control logs, before the changes of
  section 0 item 3), `ctl/` (the controls on the frozen script), `mut_table.md`.
- `logs/`: runs of record.

## 8. Slips

- `direct_indep` first used `dict(a, **{4: ...})` with an integer key (`TypeError`); fixed in development.
- The "live" bar of `direct_indep` could not tell random tails from true tails (control `dir-tails-true` silent); the bar
  was changed in development (section 0 item 3). The threshold 5 was chosen after the factor 22 was seen.
- `own-slope` as first written made the symbolic jets blow up (no result in 19 minutes); stopped by pid and redefined.
- The script's commit title is 74 characters (rule: 72); noticed after the push, and pushed commits are not amended.
- A Monitor call at the start failed because the tool schema was not loaded; no effect on any run.
