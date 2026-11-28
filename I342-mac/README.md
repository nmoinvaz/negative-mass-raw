# I342-mac: blind prediction of a route at leverage 0.4 to 1.0 by the frozen V3 fit and #343's frozen triples (D = 4, δ = 1e-8)

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded), numba one thread per process (`NUMBA_NUM_THREADS=1`), `nice -n 10`, at most 2 processes;
Python `~/Source/negative-mass/.venv/bin/python`. Runner negative-mass-mac-i342-me on the claude-me account.
Issue https://github.com/nmoinvaz/negative-mass/issues/342 ("Predict a route at leverage 0.4 to 1.0 blind with the frozen corrected fit").
Worktree `~/Source/negative-mass-i342`, branch `wip/i342-blind-route` (from `wip/i343-refit-24`, ba31087 = main plus #343). Code to be written:
`notes/wormhole_evolution/settled_mass_route6.py` (a driver over #313's `settled_mass_route5.py`, #317's `settled_mass_blind.py`, #343's `settled_mass_refit24.py` and
everything below them, imported unchanged). Status words as in AGENTS.md: every number is *numerical evidence*.

This file is written in stages. **Stage 1 (this commit, before the rule is applied and before any run): what is asked, what I knew, the choice rule, the bars, the checks and the order.**
Stage 1b (the route the rule selects and the frozen file) is appended after `select` runs and before the freeze is pushed; stage 2 (mutations with their computed effects) after the
development runs and before the runs of record. Nothing in a stage is edited after its commit.

## Stage 1: what is asked

Freeze, in one file committed and pushed **before any member of the new route is evolved** (`frozen_342.json`):

1. V3's fit as #317 froze it (`I317-mac/frozen_v3.json`, key `V3_1e-2`: ε = 1e-2, B = 0's second-order part subtracted, M₀ = 0.223086, fourteen members), copied unchanged.
2. Three fits at ε = 1e-3 (REF reading, no subtraction) from #343's code on this branch (`settled_mass_refit24.py`, b450e9a), full precision, not retyped:
   ALL with e12 (24 members; printed 0.22917, 0.29798, 0.71565), ALL without e12 (23; 0.22849, 0.30721, 0.70870) and the fifteen's (#295's frozen P4; 0.22963, 0.28342, 0.76577).
3. The route, selected by the rule below, applied to stored data only.

Then run the route at h = 0.01 and 0.005 (three members) and predict each member's settled mass M with the four frozen predictors. **Acceptance (each can fail):** every new member within
6e-5 of V3's prediction, or the residuals reported with the leverage; the same for each of #343's three triples, reported side by side; each check has a `--mutate=` whose effect is
computed before it is declared; #314's PPRED planted data through the analysis code first.

## Stage 1: what the frozen predictors are

M_pred = r_th (M₀ + a γ₁ + b γ₁² + c ṙ_th), M₀ = 0.223086, at h = 0.005. V3: (γ₁, r_th, ṙ_th) read at ε = 1e-2 by #296's `read`, with B = 0's offsets (r_th − 1 = −1.41156e-4,
ṙ_th = −3.23968e-4, frozen in `frozen_v3.json`) subtracted from every member's r_th and ṙ_th, (a, b, c) = (0.229606394834, 0.131548678788, 0.558734349701).
The triples read at ε = 1e-3 (REF: #266's `member_at` on the pair's mean profile, #267's `speed_at` there), no subtraction. The bar is 6e-5 for each.

Residual history of these predictors on routes read before this issue (all stored, none is the new route):

| predictor | N (#295) | X (#305) | Y (#313) |
|---|---|---|---|
| P4 (the fifteen's triple) | ≤ 2.2e-6 | +9.0e-5, +2.13e-4, +1.98e-4 | +2.87e-5, +5.28e-5, +1.83e-5 |
| V3 (#317) | ≤ 2.1e-6 | +3.35e-5, +7.32e-5, +7.73e-5 | not computed before this README |
| ALL, ALL without e12 | in-sample | in-sample (+37, +67, +31 and +36, +60, +14 ×1e-6 in-sample) | in-sample (Y1 +1.0, Y2 −18.2, Y3 −49.2 ×1e-6) |

## Stage 1: what I knew before the rule below was written (stated, not hidden)

1. I read #313's note and raw README before this one. Its table lists, for the sixteen stored h = 0.02 tunings, the leverage in **P4's** fifteen-member design. The runner-up of its rule, after Y
   = (x_c, w) = (5.0, 0.7), is (4.0, 1.0) (S = 1.341; leverage 0.109, 0.518, 0.714; ṙ_th −6.5e-4, −1.18e-3, −2.6e-4); then (4.5, 0.7), (3.5, 1.0), (2.5, 0.25), (2.5, 0.35). (4.5, 1.0), (5.0, 1.0)
   have a largest leverage of 1.13 and 1.85 in P4's design.
2. The issue asks for leverage in **V3's** design, which I had not computed for any candidate. For the used routes I computed it before writing the rule (development calibration on stored runs only,
   `scripts/cal_lev_h.py` here): the leverage of N1 to N3, X1 to X3, Y1 to Y3 in V3's fourteen-member design at ε = 1e-2 is, at h = 0.005, 0.070, 0.189, 0.328; 0.294, 2.201, 3.502; 0.099, 0.498, 0.777 and,
   read from the stored h = 0.02 tuning runs at ε = 1e-2 (V3's offsets subtracted), 0.071, 0.189, 0.328; 0.296, 2.207, 3.507; 0.100, 0.500, 0.781: the same to 1 %. (The ε = 1e-3 readings are not
   a usable proxy: they give 0.054 to 10.7 for the same members.) So the rule reads the stored h = 0.02 members at ε = 1e-2.
   The training leverage in V3's design: maximum 0.415 (W3), mean 0.214.
3. Because P4's and V3's leverages for the same members are close, I **expect the rule to select (4.0, 1.0)**; this is a prior, not an input.
4. I have not computed V3's residual on Y or on any candidate before this README. I know #317's V3 residuals on X and #313's and #343's results on Y.
5. Prior (not a criterion): V3 inside the bar at the member of lowest leverage, the residual growing with leverage and the speed |ṙ_th'|; whether the largest member passes 6e-5 I do not know. #317's X1 (leverage 0.29)
   missed by 3.4e-5, 0.56 of the bar.

## Stage 1: the choice rule (applied by `settled_mass_route6.py select`, on stored data only)

**Candidates.** The TUNED lines of `I295-mac/dev/logs/tune_xc*_w*_h0.02*.log` and `I305-mac/dev/logs/tune_xc*_w*_h0.02*.log` (a later log of the same (x_c, w) replaces an earlier one), each three
points with B tuned at h = 0.02 to within 1 % of γ₁ = 0.012, 0.048, 0.075 and its stored run under `dev/runs_dev` of the same raw folder. **Routes already used are not candidates:**
N (3.5, 0.75), X (4.0, 1.5), Y (5.0, 0.7), and W (3.0, 1.0), C (4.0, 0.5) and the families B and δ (tuned in other folders, so not in these logs). No new candidate is tuned and none is run.

**A candidate counts only if**
- (a) all three targets stall and have a member (a TUNED line with γ₁), and the stored run reads at ε = 1e-2 and 1e-3 with finite (γ₁, r_th, ṙ_th, t_dep);
- (b) in **V3's design** (the fourteen training members at ε = 1e-2 with B = 0's frozen offsets subtracted, design columns γ₁, γ₁², ṙ_th'; leverage L = aᵀ(AᵀA)⁻¹a) the leverage of every one of the three
  members, read from the stored h = 0.02 run at ε = 1e-2 with the frozen offsets subtracted, is at most 1.0 and the largest is at least 0.4 (the issue's wording; the training maximum is 0.415).

**Selected:** the counting candidate with the largest S = L₁ + L₂ + L₃; candidates whose S is within 0.01 of the largest are ordered by the smaller largest |ṙ_th'|. No condition on ṙ_th' and no
separation guard (the separation from B, W, C, N, X, Y is a check after the runs). If no candidate counts, I stop and report instead of relaxing (a) or (b).
The offsets and the design are the frozen ones (h = 0.005, `frozen_v3.json`); the rule reads h = 0.02 members only for γ₁ and ṙ_th' and evaluates no predictor and no M.

## Stage 1: the bars and checks (gating unless marked; a failure is reported as *not met* with its numbers and no bar is changed after the first run of record)

| id | what |
|---|---|
| **PV3** | M − (V3's prediction) within 6e-5 at all three new members, h = 0.005. Reported with each member's leverage in V3's design, γ₁, ṙ_th', the static-profile fit's rms |
| **PA24, PN23, P15** | the same for the ALL (24), ALL without e12 (23) and the fifteen's triples at ε = 1e-3 (the issue's "the same for each of #343's three frozen triples"); the four are tabulated side by side |
| **LEV6** | at h = 0.005, in V3's design, every new member's leverage ≤ 1.0 and the largest ≥ 0.4 |
| **GIT6** | `frozen_342.json` is tracked, unmodified and in a pushed commit of the raw repository before any run output of the new route is read; the record refuses without it |
| **FRZ6** | the frozen file's V3 entry equals `I317-mac/frozen_v3.json` bit for bit; its three triples, V3's coefficients and offsets equal the refits recomputed now from the stored runs, to 1e-9; the inputs' sha256 |
| **REP343, REP317** | the frozen triples equal #343's printed (a, b, c) (five digits) and V3's equal #317's printed (six digits), to half a unit of the last printed digit |
| **RDREF** | the member reader used for the new route (#296's `read`, from `load_point`) returns the REF reading of #343 bit for bit on the stored Y1 to Y3 at ε = 1e-3 |
| **SEPY** and #313's SEPB, SEPW, SEPC, SEPN, SEPX | the new members' r_th or ṙ_th differs from each earlier route's curve at the same γ₁ by more than 5 times the point's own h difference |
| inherited from #313 (unchanged code) | CFG, FAM0, RUNS, BR, STL, EVT, RC5, RC4, RC8, RH (≤ 5e-5), TGT (γ₁ within 3 % of its target), HST, FITQ (the static fit's rms ≤ 1e-4, #283's bar; a failure is a result), LEVB (leverage in P4's design, ≤ 1.0 and ≥ 0.40), P4, REP5 (#305's X2 at h = 0.005 reproduced bit for bit from its stored bracket), FRZ |
| **planted cases** | #314's PPRED data through #343's fit and prediction code; and planted members that follow V3's form (with B = 0's offsets) and each triple's form exactly, through the frozen file's reader and the analysis's prediction function (residual ≤ 1e-12), with the same data at a × 1.05, c × 0.8 and a 1.5-times offset firing the bar; #313's PMEM, PDEP, PTD, PFIT, PPRED4, PSEP3, PLEV, PBAND |

LEV6 is my reading of the title's "0.4 to 1.0" as for #313's LEVB, now in V3's design; if the new members' leverage at h = 0.005 falls outside the band the residuals are still reported.
Post hoc readings, declared now so the runs of record do not change (they gate nothing): the four predictors' residuals against leverage over the twelve held-out members (N, X, Y and the new route);
V3 at other ε; refits including the new route; the change of V3's prediction between a member's ε = 1e-3 and 1e-2 readings (#317's post hoc 4) at the new route; a second roundoff realization (p*_h bisected from another bracket).

## Stage 1: procedure and stop condition

1. This README, committed and pushed. 2. `settled_mass_route6.py select` (log `dev/select.1.log`), `planted` (`dev/planted_1.log`). 3. `freeze` writes `frozen_342.json`; commit and push it with stage 1b and the script
(branch `wip/i342-blind-route`); post "frozen" with the raw commit. 4. The development part (`--part=dev`) runs the analysis code on **the stored Y route** as a stand-in for the new route
(its runs are #313's, read only, so no member of the new route is evolved), and the mutations on it; stage 2 declares their effects; post "criteria declared". 5. The runs of record: brackets, `pstar`, `job`,
`member` at h = 0.005 and 0.01 for the three members, #305's X2 at h = 0.005, then the second realization; the analysis of record; the mutations of record.
A single run not finished in 1 h of wall time is stopped and reported. Logs are never overwritten; reruns are numbered. Processes are stopped only by PID. Output of the new route goes to `runs/` here.

## Stage 1b: the selection and the frozen file (code: negative-mass branch `wip/i342-blind-route`, commit 7fe01b8, `settled_mass_route6.py` sha256 470f3b6d…d593; stage 1 above is raw commit d67f153d)

`settled_mass_route6.py select` (`dev/select.1.log`, exit 0, 35 s; stored data only, no M used): the design of the fourteen in V3's frame has leverage maximum 0.4153 (W3), mean 0.2143. Of the candidates:

| (x_c, w) | leverage at γ₁ = 0.012, 0.048, 0.075 (stored h = 0.02 run at ε = 1e-2, V3's offsets subtracted) | S | largest \|ṙ_th'\| | counts |
|---|---|---|---|---|
| **(4.0, 1.0)** | 0.111, 0.532, 0.763 | **1.406** | 1.08e-3 | yes, selected |
| (3.5, 1.0) | 0.095, 0.371, 0.522 | 0.987 | 1.37e-3 | yes |
| (4.5, 0.7) | 0.085, 0.333, 0.518 | 0.935 | 1.40e-3 | yes |
| (2.5, 0.25), (2.5, 0.35), (3.0, 0.25) | max 0.542, 0.488, 0.454 | 0.740, 0.681, 0.641 | 2.5e-3, 2.5e-3, 2.4e-3 | yes |
| (4.5, 1.0), (5.0, 1.0) | max 1.200, 1.942 | 2.119, 3.281 | | no: a leverage above 1.0 |
| (3.5, 0.35), (4.0, 0.35), (4.0, 0.7) | max 0.368, 0.343, 0.367 | | | no: largest below 0.4 |
| (2.0, 0.25), (2.0, 0.35), (2.5, 0.7) | | | | no: no stall or no member at all three targets |

Not candidates (used): N (3.5, 0.75), X (4.0, 1.5), Y (5.0, 0.7). **Selected: (x_c, w) = (4.0, 1.0), S = 1.406** (runner-up 0.987, no tie), as stage 1 expected from #313's P4-design table
(0.109, 0.518, 0.714 there). B = 0.06225, 0.1196, 0.1463 (the stored h = 0.02 tuning of #305, γ₁ = 0.01202, 0.04785, 0.07442 at ε = 1e-2). The three members are named Z1, Z2, Z3.

`planted` (`dev/planted_1.log`, exit 0, 14 checks, before the freeze): #314's PPRED through #343's code, PL6_EXACT (planted members following each of the four predictors return 2.8e-17), PL6_A (a × 1.05: 8.6e-4 to 8.7e-4),
PL6_C (c × 0.8: 1.1e-4 for V3, 1.7e-4 to 1.8e-4 for the triples), PL6_OFF (V3 with a 1.5 times larger offset: 1.1e-4), PBAND6, and #313's PMEM, PDEP, PTD, PFIT, PPRED4, PSEP3, PLEV, PBAND.

**The frozen file `frozen_342.json`** (`freeze`, `dev/freeze.1.log`, exit 0, written before any member of the route exists; `script_git` 7fe01b8, clean):

| predictor | reading | n | (a, b, c) | from |
|---|---|---|---|---|
| V3 | ε = 1e-2, B = 0's offsets (r_th − 1 = −1.4115635095e-4, ṙ_th = −3.2396823062e-4) subtracted | 14 | 0.22960639483387427, 0.1315486787876192, 0.5587343497009509 | `I317-mac/frozen_v3.json`, key `V3_1e-2`, copied unchanged (file sha256 in the frozen file) |
| ALL, 24 members | ε = 1e-3, REF | 24 | 0.2291699593721408, 0.29798259786613746, 0.7156500279731584 | #343's `scan_fit` over its plan `ALL.with`; printed 0.22917, 0.29798, 0.71565 |
| ALL, 23 (no e12) | ε = 1e-3, REF | 23 | 0.22849014302662907, 0.30720795663109396, 0.7086964018863438 | `ALL.noe12`; printed 0.22849, 0.30721, 0.70870 |
| the fifteen's P4 | ε = 1e-3, REF | 15 | 0.2296318924, 0.2834170383, 0.7657657062 | #295's frozen constants; printed 0.22963, 0.28342, 0.76577 |

M_pred = r_th (M₀ + a γ₁ + b γ₁² + c ṙ_th), M₀ = 0.223086, bar 6e-5, h = 0.005. The route (x_c, w, B, targets, the h = 0.02 leverages) is in the file; the file also holds the sha256 of the inputs of the triples and of the script.
Nothing of the route has been evolved at h = 0.01 or 0.005 at this point; the stored h = 0.02 tuning runs were read for γ₁ and ṙ_th' only (no M printed or used).
