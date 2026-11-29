# I428-rpi5: #349's F(0) = ±1 and even families, recomputed with #347's independent pair

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, runs of record as transient
systemd units `nm-i428-*` (`OOMScoreAdjust=500`). Issue https://github.com/nmoinvaz/negative-mass/issues/428 . Worktree
`~/Source/negative-mass-i428`, branch `wip/i428-closure-eta0-pm1`, script `notes/warp/conical_closure_eta0_ind2.py`
frozen at commit @@SCRIPT_COMMIT@@ before the runs of record.

| file | sha256 |
|---|---|
| `conical_closure_eta0_ind2.py` (this script) | @@SCRIPT_SHA@@ |
| `conical_closure_eta0_ind.py` (#376, imported read-only, unedited) | @@E376_SHA@@ |
| `conical_closure_ind.py` (#347, imported read-only, unedited) | @@E347_SHA@@ |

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
3. Development runs of every control (`dev/ctl/`, one log per mutation, @@NMUT@@ of @@NMUT@@) computed the effects declared in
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
@@CHECK_TABLE@@

## 4. A failure is a result

If a check fails on real data, the run stops being a confirmation and the result is the disagreement. Nothing is
relaxed, no threshold is moved, and no check is changed after its number is seen.

## 5. Controls (`--mutate=NAME`), with the effects computed in `dev/ctl/` before they were declared

The control passes when exactly the declared checks fail.

| NAME | the change | checks that fail |
|---|---|---|
@@MUT_TABLE@@

@@REMARKS@@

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
