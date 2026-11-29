# I477-rpi5: order of F that O₊'s leading coefficient needs on #349's generic family

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i477-*` (`OOMScoreAdjust=500`). Issue https://github.com/nmoinvaz/negative-mass/issues/477 . Worktree
`~/Source/negative-mass-i477`, branch `wip/i477-generic-order`, script `notes/warp/conical_closure_eta0_ind3.py` frozen at
commit @@COMMIT@@ before the runs of record.

| file | sha256 |
|---|---|
| `conical_closure_eta0_ind3.py` (this script) | @@SHA3@@ |
| `conical_closure_eta0_ind.py` (#376, imported read-only, unedited) | @@SHA376@@ |
| `conical_closure_ind.py` (#347, imported read-only, unedited) | @@SHA347@@ |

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
5. This README is committed to negative-mass-raw before the first run of record. Then: run_01 (the planted checks and the
   guards), its post, run_02 (`launch_record.sh 02`: all 14 checks, then all 24 controls).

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
@@MUT_TABLE@@

@@REMARKS@@

## 6. Files

- `launch_record.sh N [args]`: runs the frozen script, never overwrites `logs/run_N.log`; writes `.sha`, `.time`, `.err`,
  `.rc`; the controls' logs in `logs/ctl_N/`.
- `dev/`: probes (`probe1`–`probe6`), `run_ctl.sh`, `fill_sets.py`, `ctl_v1/` (the first control logs, before the changes of
  section 0 item 3), `ctl/` (the controls on the frozen script), `mut_table.md`.
- `logs/`: runs of record.
