## Design (written before any script, any selection and any run of this issue; copy at `~/out333/DESIGN.md`)

This section is not edited after the first run of record. Later sections (stage 1b: the selection and the freeze; stage 2: the mutation effects; results) are appended below it.

### 1. What is asked

Freeze five predictors, the route rule and the bars in one file (`FROZEN.json`, a copy of this section with the coefficients at full precision) before any member of the new route is evolved.
Select a route by the rule of §3 from stored data only. Run its three members at h = 0.01 and 0.005, then predict each member's settled mass M blind with the five frozen predictors.

**Acceptance (each can fail; issue #333):**

| id | criterion |
|---|---|
| A1 | each new member's M within 6e-5 of each frozen prediction, or the residuals reported with the member's leverage in each design |
| A2 | the frozen file exists, unmodified, with its sha256 printed, and every file of the route's runs is newer than it (the commit and push are the coordinator's: this agent has no credentials, so the pushed state is not checked here) |
| A3 | every check has a `--mutate=` whose effect is computed before it is declared |

### 2. The five predictors (frozen before the rule of §3 is applied)

The form is M_pred = r_th (M₀ + a γ₁ + b γ₁² + c ṙ_th), M₀ = 0.223086, at h = 0.005. The bar is 6e-5 for every predictor and member.

| key | reading | fitted over | (a, b, c) | from |
|---|---|---|---|---|
| V3X | ε = 1e-2, B = 0's offsets (r_th − 1 = −1.41156e-4, ṙ_th = −3.23968e-4) subtracted | the fourteen and X1–X3 (17) | issue: 0.2292, 0.1480, 0.5276 | `bl.make_fit` procedure of #317's post hoc 3 (`E.fit_pred` over the seventeen), full precision computed by `freeze`; must print as the issue's four digits (REP17) |
| V3 | the same | the fourteen | 0.22960639483387427, 0.1315486787876192, 0.5587343497009509 | `I317-mac/frozen_v3.json`, key `V3_1e-2`, copied unchanged |
| ALL24 | ε = 1e-3, REF reading, no subtraction | #343's 24 members | printed 0.22917, 0.29798, 0.71565 | #343's `plan_for` / `scan_fit`, plan `ALL.with` |
| ALL23 | the same | #343's 24 without e12 | printed 0.22849, 0.30721, 0.70870 | plan `ALL.noe12` |
| P15 | the same | the fifteen | 0.2296318924, 0.2834170383, 0.7657657062 | #295's frozen P4 (`s3.CRIT3["P4"]`) |

The fourteen are B0.025, B0.05, B0.1, B0.125, e7, e9, e10, e11, W1–W3, C1–C3 (`bl.FIT`); X1–X3 are #305's members. V3X is a description on points that include X, which is what makes the new route a blind test of it.
The five coefficient sets are not refitted after the route is read.

### 3. The route rule (written before it is applied; stored data only, no new tuning, no run)

**Candidates.** The TUNED lines of `I295-mac/dev/logs/tune_xc*_w*_h0.02*.log` and `I305-mac/dev/logs/tune_xc*_w*_h0.02*.log` (a later log of the same (x_c, w) replaces an earlier one), each with a stored h = 0.02 run
(#305's scan; #342's stage 1 lists the sixteen). **Excluded as used:** N (3.5, 0.75), X (4.0, 1.5), Y (5.0, 0.7), #320's (5.0, 1.0), #342's (4.0, 1.0), and W (3.0, 1.0), C (4.0, 0.5).

**A candidate counts if** (a) all three targets (γ₁ = 0.012, 0.048, 0.075) have a TUNED member, and the stored run reads at ε = 1e-2 and 1e-3 with finite (γ₁, r_th, ṙ_th, t_dep); and
(b) in the **seventeen-point design** (the seventeen members of V3X at ε = 1e-2, B = 0's offsets subtracted, design columns γ₁, γ₁², ṙ_th'; leverage L = aᵀ(AᵀA)⁻¹a) the largest of the three members' leverage,
read from the stored h = 0.02 run at ε = 1e-2 with the offsets subtracted, lies in [1.0, 2.2] (the issue's "above 1"; X2, X3 are at 2.2 and 3.5 in the fourteen's design).

**Selected:** the counting candidate with the largest S = L₁ + L₂ + L₃; candidates whose S is within 0.01 of the largest are ordered by the smaller largest |ṙ_th'|.

**Declared fallback** (if no candidate counts only because of the leverage band in (b)): the candidate that satisfies (a) with the largest of the three leverages in the seventeen-point design, if that is at most 2.2, same tie-break.
The pick is then reported with LEV7 **not met**, and the residuals are reported as for any other. If no candidate satisfies (a), or none is at most 2.2, I stop and report; no condition is relaxed further.
The offsets and the design are the frozen ones at h = 0.005; the rule reads h = 0.02 members for γ₁ and ṙ_th' only and evaluates no predictor and no M.

### 4. What I knew before this rule was written (stated, not hidden)

1. I read #342's note, its raw README and its script (read-only, from the unmerged branch). Its stage 1b table gives the leverage of the stored candidates in the **fourteen-point** design: (4.5, 1.0) largest 1.200, (5.0, 1.0) largest 1.942 (S 2.119, 3.281), every other unused candidate at most 0.763 (largest 0.542, 0.488, 0.454 at the three x_c = 2.5, 3.0 candidates).
   #313's P4-design table gives 1.13 and 1.85 for the same two.
2. #320 ran (5.0, 1.0): P4 missed all three members by more than the bar, up to 2.6e-4. #342 ran (4.0, 1.0): V3 held to 0.78 in leverage, and V3 misses X2, X3 at 2.2 and 3.5.
3. **I have not computed the leverage of any candidate in the seventeen-point design, nor any prediction on any candidate.** Adding X1–X3 to the design should lower the leverage of members near X in (γ₁, ṙ_th), which (4.5, 1.0) and (5.0, 1.0) are, so I expect the seventeen-point leverage of (4.5, 1.0) to fall **below** 1.0, and the fallback to act.
   This is a prior, not an input.
4. Because (5.0, 1.0) and (4.0, 1.0) are excluded, I expect the pick to be (4.5, 1.0) by the main rule or the fallback.
5. Prior (not a criterion): V3 (fourteen) misses the members of leverage above about 1 in its own design, V3X holds closer because X is in its fit; I do not know whether the third member passes 6e-5.

### 5. The checks (gating unless marked; a failure is reported as *not met* with its numbers, and no bar, rule or threshold is changed after the first run of record)

| id | what | can fail by |
|---|---|---|
| **PV3X, PV3, PA24, PN23, P15** (A1) | M − predicted within 6e-5 at all three new members, h = 0.005, each predictor; reported with each member's leverage in the fourteen-point and seventeen-point designs, γ₁, ṙ_th', the static fit's rms | the data (outcome checks) |
| **LEV7** | at h = 0.005, in the seventeen-point design, every new member's leverage ≤ 2.2 and the largest ≥ 1.0 | the data (outcome check) |
| **ORDER7, FRZ7** (A2) | every file of `runs/` is newer than `FROZEN.json` and than this section's copy; `FROZEN.json` equals the five predictors recomputed now from the stored runs (V3X, ALL24, ALL23 to 1e-9, V3 bit for bit with `I317-mac/frozen_v3.json`, P15 with #295's constants) and its sha256 of the route rule text equals the one recorded | a stale or edited frozen file, an out-of-order run |
| **REP17, REP317, REP343** | V3X's coefficients equal the issue's 0.2292, 0.1480, 0.5276 to half a unit of the last digit and #317's printed seventeen-point line (in-sample maximum 2.31e-5); V3 equals #317's printed line; ALL24, ALL23 equal #343's printed REF rows | a wrongly rebuilt fit |
| **RDREF** | `E.read` at ε = 1e-3 returns #343's REF reading and plateau M bit for bit on its 24 stored members | a different reader |
| **CFG7, CONS7, RUNS7** | the frozen file's constants (bar, M₀, h, ε, member counts), two code paths agree on the new runs (1e-12), every member reads at both ε with finite values | |
| **SEPY7** | each new member's r_th or ṙ_th at departure differs from each earlier route's curve at the same γ₁ (X, Y, #342's Z) by more than 5 times the member's own h difference (#313's SEPY rule) | a route that coincides with an earlier one |
| inherited (#313's code, unchanged, by import) | CFG, FAM0, RUNS, BR, STL, EVT, RC5, RC4, RC8, RH (≤ 5e-5), TGT (γ₁ within 3 % of its target), HST, FITQ (≤ 1e-4; #313's FITQ already fails on the stored Y and on the reproduction point X2, an inherited failure that is a result), LEVB (P4's design, outcome), SEP*, P4, REP5 (#305's X2 reproduced bit for bit), FRZ | |

### 6. Planted truth before real data (controls and pass criteria written first)

All run by `planted` before the freeze, on stored readings, and again inside `analyze`:

| id | planted case | pass |
|---|---|---|
| PPRED | #314's planted data through #343's fit and prediction code (`rf.check_ppred`) | #314's own criterion, unchanged |
| PL7_EXACT | for each of the five predictors, members that follow its form exactly (V3 and V3X with B = 0's offsets in their readings), through the analysis's prediction function | max \|M − predicted\| ≤ 1e-12 |
| PL7_A, PL7_C, PL7_OFF | the same with a × 1.05, with c × 0.8 and with the offsets × 1.5 at the test members | each fires: max miss > 6e-5 |
| **PL7_MISS** | a planted route whose three members miss V3X's prediction by the known amounts +1.2e-4, −9.0e-5, +3.0e-5 (members at the real stored Y readings), judged by the same verdict function as the real members | the recovered misses equal the planted ones to 1e-12; the verdict is *missed* at the first two and *held* at the third; the same with misses of ±5.99e-5 (held) and ±6.01e-5 (missed) |
| PLEV7 | the leverage function in the seventeen-point design equals the hat-matrix diagonal, and its sum over the seventeen training members is 3 (the number of parameters) | to 1e-9 |
| PBAND7 | the LEV7 decision on planted triples: (0.2, 0.5, 0.99) false, (0.2, 0.5, 1.0) true, (0.2, 0.5, 2.2) true, (0.2, 0.5, 2.21) false, (1.5, 0.1, 0.1) true | all five |
| inherited | #313's PMEM, PDEP, PTD, PFIT, PPRED4, PSEP3, PLEV, PBAND (`s3.check_planted`, `s4.check_plev`, `s5.check_pband`) | as theirs |

A planted control that fires on real data stops the work until the cause is known; no threshold is loosened.

### 7. Mutations (`--mutate=NAME`; effects are computed on the development part before they are declared, and each is run once at the record)

The **development part** runs the analysis, frozen file included, on the stored Y route of #313 (read only) as a stand-in for the new route, so no member of the new route is evolved to compute an effect.
New: `frozen_stale7` (V3X's a + 1e-6 after loading), `swap_triples` (ALL24 and ALL23 exchanged), `order_skew7` (the frozen file's time shifted by 9.5 years), `rd_eps7` (RDREF reads at 1e-2), `sepy_self7` (SEPY compares a member with itself), `lev7_hi` (the band's upper bound 1.0 → 0.5),
`lev7_lo` (lower bound 1.0 → 3.0), `no_member_dep7` (PL7_OFF's planted offset factor 1.5 → 1.0), `bar_shift7` (bar 1e-4 in CFG7), `cons_skew7` (M × (1 + 1e-9) in CONS7), `no_run7` (a member read treated as missing),
`miss_bar7` (PL7_MISS judged with a bar of 1e-3), `plev_trace7` (PLEV7's design is the fourteen's, not the seventeen's), `sel_design14` (the rule reads the fourteen-point design: `select` must change its selection or leverages), `v3x_is_v3` (V3X's coefficients replaced by V3's after loading).
From #317's and #313's drivers (unchanged code): `coef_a`, `coef_c`, `no_rscale`, `no_subtract`, `sub_sign`, `eps_swap`, `test_swap`, `no_speed`, `m0_shift`, `asym_sign`, `no_run`, `mass_exponent`.
Mutations whose effect cannot be computed in the time (3 h on this machine) are reported as *not computed*, not declared. A check that fails without a mutation cannot newly fire under one, so a mutation's declared set is read less the checks failing in the record's own baseline.

### 8. Runs, order and stop conditions

1. This section, saved. 2. `settled_mass_route7.py freeze` writes `FROZEN.json` (the predictors, the rule text, the bars; before `select`). 3. `select` (log kept; stored data only) writes `route.json`; `planted` runs; both before any run of the route.
4. Development part and its mutations (stage 2 appended). 5. Brackets at h = 0.005 and 0.01 (first sign change of the fate over A = 1e-4 × 2^k, #283's), `pstar`, `job`, `member` per point and h, `nice -n 10`, at most 4 processes, `OMP_NUM_THREADS=1`.
**Pilot:** the costliest member (the largest B, at h = 0.005) first, timed. If the six runs project beyond 2.5 hours, the projection goes into REPORT.md and h = 0.01 is run for all three first.
A single run not finished in 20 minutes is stopped (by PID) and reported. Logs are never overwritten. 6. `analyze` (record), then the mutations of record, then the post hoc blocks (gate nothing: the five predictors at the other readings, refits including the new route, the member's h change).
Raw output goes to `~/out333/raw/I333-negative-mass-sprite1/` (README first); `RAW_ROOT` of the imported modules is reassigned from `--raw` (`~/raw333/r`) after import, no imported file edited.
Route members are named U1, U2, U3 (the letter is unused in earlier notes).
