# An anchor and a table sized by κ for `hs.KChart`, and a guard in `lin.Chart` (#337)

Code [chart_anchor.py](chart_anchor.py), output [chart_anchor_output.txt](chart_anchor_output.txt); the change is in [horizon_sector.py](horizon_sector.py) (`KChart`) and [linear.py](linear.py) (`_solve_delta`).
From #310's recommended task 1 ([static_c1_all.md](static_c1_all.md) Sec. 9). Status words as in AGENTS.md. No sentence says a result is new.

## 0. Design (written before any run of record, copy in negative-mass-raw `I337-negative-mass-sprite2/DESIGN.md`)

### 0.1 What changes

| piece | before (main 3a6fc45) | after |
|---|---|---|
| `lin._solve_delta(Pi, par, tab, guess)` | returns the extrapolated cubic when the root of δ = Π E(ρ_h + δ) lies outside the table [ρ_lo, ρ_hi] | raises `ValueError` when it does; same floats when it does not |
| `hs.KChart(c, pi_max=60, pi_min=2, mut=None)` | anchor Π = 1 at ρ_c = 1, table by `pi_max` alone | new keyword `rho_c=None`: `None` is the stock chart, bit for bit; a number anchors Π(ρ_c) = 1 there and sizes the table by κ so that it reaches Π = `pi_max` (the code of #310's `KChartRc`) |

"Beyond the table" means: G(δ) = δ − Π E(ρ_h + δ) is increasing in δ, so the root lies in [δ_lo, δ_hi] (the table ends) iff G(δ_lo) ≤ 0 ≤ G(δ_hi), with E from the cubic of the table.
The guard evaluates this at the ends only when the solver's answer is within 1e-6 of an end, so the cost is nil for queries inside.

### 0.2 Order of work

1. The users of the chart are listed (Sec. 0.6) from a grep of every import of `horizon_sector` and `linear`.
2. The reference outputs of main are dumped (`chart_anchor.py dump`), before any edit of the code.
3. **Instrument main**: a copy of main with counters in `lin._solve_delta` (queries, brute-force "beyond the table" test G(δ_lo) > 0 or G(δ_hi) < 0 at every call, the guard's own near-end test, min and max Π) is run on each user's check. If any user queries beyond its table, stop and report before the raise is made.
   Control of the instrument (planted): on the planted queries of G0 it must count exactly the planted beyond-table ones (mutation `instr_off`).
4. The change is made. Bit-identity against the reference dump comes first (B-series), per class and per member, before any other check of the new code.
5. The new checks, their mutations, then the reruns of the users' checks.

### 0.3 Planted cases and controls

Each check below can fail. The mutations are listed in 0.5; their effects are computed in the development runs (`dev/`) and written into `DECLARED` before the runs of record.

**G0, the guard on planted queries (known answer by construction).** Charts `lin.Chart(c)` with defaults at c = −1.5, −1, −0.5 and `hs.KChart(c)` at c = −1, −0.5 (the stock table). The table ends give Π_hi = δ_hi / E(ρ_hi) and Π_lo = δ_lo / E(ρ_lo) < 0, from the table's own lnE, in Python, not through `_solve_delta`.
The root is beyond the table exactly when Π > Π_hi or Π < Π_lo (G is monotone), so the answer is known without running the guard.
Queries Π_hi (1 + ε) and Π_lo (1 + ε) for ε = 1e-9, 1e-6, 1e-3, 1, 1e3 must raise (10 per chart); Π_hi (1 − 1e-9), Π_lo (1 − 1e-9), Π = 0, ±1e-30 must not (4 per chart).
The same queries go through `lin.bg`, `lin.rho_of_x`, `hs.jetsK` and `hs.gaugeK` (the last two from inside nested compiled code), so the exception is seen through every entry. Pass: raised set = predicted set, exception type `ValueError`, 14 queries × 5 charts × 4 entries.

**G1, `chart_short` (the issue).** For each of the 20 members of #212 (c = −10 … −0.01), the chart with #310's anchor ρ_c = ρ_h + 1 and the stock sizing `pi_max = 1e12` (`rho_c` given, the table sized by `pi_max` only: the mutation of #310) is queried at Π = 1e12.
The table's own Π_hi (as in G0) predicts raise iff Π_hi < 1e12; #310 reports the table short at c = −10 and −0.01 only. Pass: raised set = predicted set = {−10, −0.01}. A different set is reported as a discrepancy, not adjusted.
The reference (main) at the same two members returns without error and ρ(1e12) is wrong: C0 5.4e-1 at c = −10 and 5.3e-1 at c = −0.01 (#310). The dump of main reproduces both to within a factor of 2 (control that the old behavior was silent).

**S1, the table sized by κ.** `hs.KChart(c, pi_max=1e12, rho_c=ρ_h+1)` at the 20 members: Π_hi ≥ 1e12, ρ_hi equals `KChartRc`'s, and Π = 1e12 and −2 (the interior) do not raise. Pass: all 20.

**C0, the chart against mpmath (acceptance 2).** At the five members c = −10, −3, −0.5, −0.1, −0.01 with the stock class `hs.KChart(c, pi_max=1e12, rho_c=ρ_h+1)`:
- C0s: the check `check_C0` of `static_c1_all.py` (imported, read-only) on that class: relative error of ρ(Π) in ρ − ρ_h, bar 1e-9, Π = 1e-4, 1e-2, 0.25, 1, 4, 25, 1e3, 1e6, 1e8, 1e10, 1e12.
- C0i: an independent reference (own mpmath code, 40 digits, A written from the closed form, ρ_h by `findroot`, ρ(Π) from ln Π = ln((ρ − ρ_h)/(ρ_c − ρ_h)) + ∫(2κ/A − 1/(r − ρ_h)) dr), same Π, same bar. It shares with C0s the formula of A and the equation d ln Π/dρ = 2κ/A, nothing else.
- P0, planted truth for C0i: the same reference code run on A = 1 − ρ_h/ρ with ρ_h = 2 (κ = A′(ρ_h)/2 = 1/4) and anchor ρ_c = 3, where 2κ/A = (1/ρ_h)(1 + ρ_h/(ρ − ρ_h)) integrates in closed form to ln Π = (ρ − ρ_c)/ρ_h + ln((ρ − ρ_h)/(ρ_c − ρ_h)). Pass: ρ(Π) of the reference against the closed-form inverse (Lambert W) to 1e-30 at Π = 1e-4 … 1e12. Run before C0i is trusted.
- The other 15 members are run the same way (extension, not in the acceptance).
- A1 anchors: C0i at c = −1.5 with ρ_c = 1, 3 and ρ_h + 1; and R1: ρ(Π = 1) = ρ_c to 1e-13 at the 20 members.

**B, bit-identity of the default arguments (first check of the new code).** The reference dump of main and the dump of the new code are compared byte for byte (`tobytes`):
- B1, per class and per member: `lin.Chart(c)` defaults, `lin.Chart` as built by each user (c, ρ_c, σ*, p_max, q_int recorded by the instrument), `hs.KChart(c)` defaults, `hs.KChart(c, pi_max=1e12)`, `hs.KChart(c, pi_max=400)` at the 20 members of #212 (those that cannot be built raise on both, same message). `par` and `tab` equal.
- B2, evaluations on node sets: Π = 0, 80 values log-spaced between 1e-8 and 0.999 Π_hi, 40 negative values between −1e-8 and 0.999 Π_lo, and 40 values on [−1, 1] from a fixed seed; per chart the 15 outputs of `hs.jetsK(1, −Π)`, `lin.bg` at the (p, σ) with that Π, `lin.rho_of_x`, `hs.gaugeK`. Equal bytes.
- B3, `hs.KChart(c, pi_max=pm, rho_c=ρ_c)` against `KChartRc(c, ρ_c, pm)` of `static_c1_all.py` (imported): `par`, `tab` equal at 20 members; with `rho_c` given the table is sized as `KChartRc` with the `pi_eff` of #310.
- The comparison runs two processes (main code from `~/out337/ref`, the new code from the worktree): `chart_anchor.py dump DIR OUT.npz`, then `chart_anchor.py compare REF.npz NEW.npz`.
- Control: `--mutate=ulp` moves one table entry of the new dump by 1 ulp; B1 must fire.

**U, the users query inside their tables.** The instrument of 0.2 step 3 reports per user check the number of queries, the number beyond the table by the brute test, and Π_min, Π_max. Pass (for the change to leave verdicts alone): zero beyond at every user.
A user with a nonzero count stops the work and is reported.

### 0.4 Pass rules

| id | pass |
|---|---|
| G0 | raised set = predicted set at 5 charts × 4 entries |
| G1 | raised set = {−10, −0.01} = the set predicted from Π_hi < 1e12 |
| S1 | Π_hi ≥ 1e12 and no raise at 20 members |
| C0s, C0i | ≤ 1e-9 at the five |
| P0 | ≤ 1e-30 |
| A1, R1 | C0i ≤ 1e-9 at three anchors; R1 ≤ 1e-13 |
| B1, B2, B3 | byte equality, all members |
| U | 0 beyond-table queries at every user |
| each `--mutate=` | exit non-zero, fired set = `DECLARED` |

No threshold is changed to make a check pass; a control that fires on real data stops the work.

### 0.5 Mutations (changes of the code under test, or of the check's input)

| name | what | declared effect (to be computed in `dev/`) |
|---|---|---|
| `guard_off` | the new raise replaced by nothing (main's behavior) | G0 (all 10 raise cases per chart), G1, S1 not, U not |
| `guard_hi_off` | upper end not checked | G0 hi cases, G1 |
| `guard_lo_off` | lower end not checked | G0 lo cases |
| `guard_tol` | the guard raises only if G(δ_hi) < −1e-3 δ_hi (slack) | G0 at ε = 1e-9, 1e-6 |
| `chart_short` | `by_kappa` sizing replaced by the stock `pi_max = 1e12` table at the anchor | C0s and C0i raise at c = −10, −0.01 (issue), S1 |
| `anchor_off` | `rho_c` ignored (always 1) | R1, C0 at members with ρ_h + 1 ≠ 1, B3 |
| `default_shift` | the default `p_max` of `KChart` + 1 | B1, B2, B3 (nothing else) |
| `ulp` | one table entry of the new dump moved by 1 ulp | B1 |
| `c0_kappa` | the reference of C0i with κ → 1.01 κ | C0i, P0 not |
| `p0_wrong` | planted closed form with the log term dropped | P0 |
| `instr_off` | the counters of the instrument disabled | the instrument control (G0 under instrument) |

### 0.6 The users of the chart on main, and their checks

Filled in Sec. 1 from the grep. Reruns run cheapest first, each timed; if the full set projects past the budget, the rest rest on B2 on their node sets, and the table says which verdicts were rerun and which rest on bit-identity.

(The sections below are written after the runs.)
