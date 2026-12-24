# Design of #332 (saved before the first run of record; the opening section of notes/wormhole_evolution/settled_mass_trajectory.md)

## Design (written before any run of record; copy saved as `~/out332/DESIGN.md` at that moment)

Nothing below was changed after the first run of record. Staging, in order: (1) this section; (2) `--part=controls`: the controls and planted cases and the effect of every mutation on them, which compute no table of the
quantity; (3) the declared mutation effects (section "Controls and mutations", filled from step 2); (4) `--part=record`: controls, planted cases, then the table and the verdicts; (5) the mutations on the record.
One load of the stored runs and two readings (Y3 at ε = 1e-3 and 2e-2) were made before this section to see that the loaders work with `--raw`; no prediction and no quantity was computed.

### The quantity

For a member n read at ε (the reference reading: #266's `member_at` on the pair's mean profile at the first t where |odd|/r reaches ε, #267's `speed_at` there; imported through `settled_mass_eps_scan.ref_read`) the frozen V3 form is

    pred_ε(n) = r_th'(n, ε) · (M₀ + a_ε γ₁ + b_ε γ₁² + c_ε ṙ_th'(n, ε)),    r_th' = r_th − (r_th(B0) − 1),  ṙ_th' = ṙ_th − ṙ_th(B0)  both at the same ε,

with (a_ε, b_ε, c_ε) the least-squares fit of y = M/r_th' − M₀ over the **fourteen** (B0.025, B0.05, B0.1, B0.125, e7, e9, e10, e11, W1–W3, C1–C3; the fifteen without e12) at the same ε, as #317 froze it at ε = 1e-2
(`blind.make_fit`, `blind.predict`, unchanged). M is the plateau, one number per member. The quantity is

    D_n(a, b) = pred_b(n) − pred_a(n)    for the ε pairs (a, b) of {2e-3, 5e-3, 1e-2, 2e-2}: six pairs (three consecutive: 2e-3→5e-3, 5e-3→1e-2, 1e-2→2e-2).

This is #317's post hoc block 4 with ε = 1e-3 replaced by the pairs above. Because M is one number, D_n(a, b) = (M − pred_a) − (M − pred_b): the difference of two residuals (check IDENT).
Reported beside it, non-gating: D split into a **state part** pred_b(state_b) − pred_b(state_a) (the member's motion through the fit at b) and a **coefficient part** pred_b(state_a) − pred_a(state_a); the same D
with one fixed fit (the ε = 1e-2 fit applied to the readings at every ε, B0 at 1e-2 subtracted: `D_fix`).

Members. **The fourteen** (fit set), **N1–N3** (#295), **X1–X3** (#305), **Y1–Y3** (#313): 14 + 3 + 3 + 3 = **23** members. The 23 is the count of every verdict below. #317's text says 21; I cannot reproduce 21 as the
fourteen plus N plus X (that is 20). 21 = the fifteen (with e12) + N + X (the set before Y was stored), and 24 = all stored members; both are reported as sensitivity sets (S21, S24), **not** used for a verdict.
e12 is a table row (marked), because its D is a prediction by a fit that does not contain it.

### Readings and the 2e-2 reading

ε = 2e-3, 5e-3 and 1e-2 (and 1e-3, which block 4 needs) are the readings #323 printed for all 24 members; they must equal its printed member table before anything else is computed (REP323).
**ε = 2e-2 is the only new reading.** It was computed by #317's post hoc code for the fourteen, N and X, and printed there as residuals and in-sample errors, not as readings, and for Y not at all.
The 2e-2 readings are controlled by #317's printed V3 residuals at X1–X3, its largest N, its in-sample maximum and B0's offsets at 2e-2 (REP317E), and by the planted reader at 2e-2 (PRD2).

### Columns of the table (every pair, every member)

D, its two parts, D_fix; Δṙ_th, Δr_th, Δγ₁ between the readings (V3-corrected, the values that enter the form; the raw reading's Δṙ_th is also printed: it differs from the corrected by B0's change, common to all members);
leverage in the V3 design of the fourteen at ε = b (`blind.leverage`); the static fit's rms at each reading: FITQ's quantity, `settled_mass_route4.rms_at(entry, t_dep)`, the largest rms of the static-member fit among the stored rows
within 0.5 of the reading's departure time (#283's FITQ, the code the training scripts import), at ε = a, ε = b and their maximum. The fourteen's largest |D| per pair (their spread) is printed per pair.

### Acceptance and the rules written before the data

1. **CR1.** With S = 2.0e-5 (the issue's spread of the fourteen; it is #317's 2.01e-5 at the pair 1e-3→1e-2). **CR1-Y**: |D| ≤ S at each of Y1, Y2, Y3 at every one of the six pairs. **CR1-X**: |D| ≥ 2S = 4.0e-5 at each of X1, X2, X3
   at every one of the six pairs. CR1 = both. If it fails the table is the report. Non-gating beside it: the same rules with S taken as the fourteen's own largest |D| at that pair (the issue's 2.0e-5 may not be their spread at a pair
   other than 1e-3→1e-2; if the fourteen exceed 2.0e-5 at a pair that is printed as a discrepancy of the premise, not repaired), the rules at the three consecutive pairs only, and N1–N3 against S.
2. **CR2.** Spearman ρ (scipy `spearmanr`, average ranks) between |D_n| and |Δṙ_th'(n)| over the 23 members, at each of the six pairs; **ρ ≥ 0.8 at all six**. Non-gating beside it: the same on the raw Δṙ_th; the pooled value (23 × 6);
   ρ over S21 and S24; ρ of |D| against |Δr_th|, |Δγ₁|, leverage and the rms (the question "motion between readings rather than leverage" is read from these side by side).
3. A mutation per check; its effect is computed in step 2 before it is declared.

Exit codes. Without a mutation the script exits 1 if any check fails, outcome checks included (CR1, CR2: "can fail"); 0 otherwise. Controls and planted checks always run first and all of them are evaluated; **if one fails on the stored data the
table is not computed** (the work stops until the cause is known; no threshold is changed to make a control pass). With `--mutate=NAME` the exit code is 1 when the mutation newly fires exactly its declared set, 3 when the fired set differs from the declared one,
4 when it fires nothing; the printed line says MATCH or DIFFERENT. A mutation never exits 0.

### Controls (stored data; all gating, all before the table)

| id | what must hold |
|---|---|
| CFG | M₀ = 0.223086 equals B0's plateau to 1e-6; the fourteen are those of #317; the 23 and the six pairs; S = 2.0e-5, factor 2, ρ bar 0.8 |
| RUNS | every member and B0 reads finite at ε = 1e-3, 2e-3, 5e-3, 1e-2, 2e-2 |
| RDR | `ref_read` (used here) equals #296's `E.read` (through #317's `load_stored` for X, Y) in t_dep, γ₁, r_th, ṙ_th and M to 1e-12 at every member and ε (what the two share is the `member_at`/`speed_at` calls) |
| REP323 | the readings at ε = 1e-3, 2e-3, 5e-3, 1e-2 (γ₁, r_th, ṙ_th, t_dep; 24 members) equal #323's printed member table to half a unit of the last printed digit (384 numbers) |
| B0CTRL | B0's t_dep, r_th − 1, ṙ_th at 1e-3, 2e-3, 5e-3, 1e-2 **and 2e-2** equal #296's printed table (`parse296_b0`) to half a unit |
| RMSCTRL | the rms of FITQ's quantity at ε = 1e-3 of all 24 members and B0 equals the printed rms(fit) of #313's output (3 digits) to half a unit |
| FRZ317 | the V3 fit at ε = 1e-2 over the fourteen equals #317's frozen (a, b, c) (`I317-mac/frozen_v3.json`) to 1e-9 and B0's offsets to 1e-12 |
| REP317 | the frozen prediction at ε = 1e-2 equals #317's printed values: (a, b, c), in-sample and leave-one-out maxima, X1–X3 (r_th', ṙ_th', M, predicted, M − predicted) and N1–N3's M − predicted, to half a unit of the last printed digit |
| REP317D | D at the pair 1e-3→1e-2 for the fourteen, N and X (20 numbers) equals #317's block 4 to half a unit of its two digits (this tests the quantity's definition at a pair #317 printed) |
| REP317E | at ε = 2e-3, 5e-3, 2e-2: V3 residuals at X1–X3, the largest N and the in-sample maximum equal #317's post hoc block 2 (3 and 2 digits); B0's offsets (this tests the fits and the new readings at 2e-2) |
| IDENT | D equals (M − pred_a) − (M − pred_b) computed by `settled_mass_eps_scan.scan` (a different fit and prediction code, `s3.fit`) from `reading_sets`' V3 readings, to 1e-10, all members and pairs |

### Planted cases (through the same code, controls and pass rules written here)

- **PRD2** (reader at 2e-2): #323's `check_prd` (planted pairs with a second-order part −1.41 ε² and drift, four trajectories, h = 0.01 and 0.005), its GRID set to (2e-2,): the planted reading equals the independent expectation
  within #323's bars (t_dep 2e-5, γ₁ 1e-5, r_th 1e-7, ṙ_th 5e-6; WJ's γ₁ and r_th). Reported, not gating: the reading against the exact analytic value.
- **PLD** (the quantity and the rank, closed form): 24 synthetic members at the stored names, per-ε readings given directly to the table code (M per ε is the planted form value, so the fourteen are fitted exactly at every ε:
  the planted (a, b, c) = (0.2296, 0.1315, 0.5587)), B0 and a common offset (−1.41 ε², −3.24 ε²) at every reading; per member a planted drift of ṙ_th' of distinct size, ≥ 8 % apart, signs mixed, u(ε) = (0, 0.3, 0.7, 1.0) × the member's d_n;
  γ₁ and r_th' fixed. Known: D_n(a, b) = r_th' c d_n (u_b − u_a) to 1e-12 (check at all six pairs), ρ(|D|, |Δṙ_th'|) = 1 exactly at all six pairs; the **raw** ρ against the planted raw Δṙ_th is given by an independent
  rank formula (1 − 6Σd²/(n(n²−1)) on `argsort`-ranks) and must equal the code's to 1e-12. The planted X-like (d ≥ 3e-4) and Y-like (d ≤ 3e-5) members pass CR1 on this plant, as designed.
- **PLD-anti** (the Spearman rule must fail): the same, but the drift is in γ₁ (|Δγ₁| ranks reversed against |Δṙ_th'|, the ṙ_th' drift 1e-3 of the γ₁ part). Known by construction: ρ = −1 at all six pairs. The code's ρ equals −1 to 1e-9 and CR2's rule returns **fail**.
- **PLR1** (rule of CR1): fixed arrays: a pass case (Y ≤ 1.5e-5, X ≥ 5e-5, all pairs) returns met; fail cases each return not met in exactly the declared half: one X at one pair 3.9e-5; one Y at one pair +2.1e-5; one Y at one pair −2.5e-5 (sign).
- **PLR2** (rule of CR2): block reversals of the rank vector of 23 (n(n²−1) = 12144): reversing 10 ranks gives ρ = 1 − 6·330/12144 = 0.8370 (must pass), 12 ranks gives 1 − 6·572/12144 = 0.7174 (must fail). The code's ρ equals these to 1e-12.
- **PLE** (end to end through readers): #323's 24 planted stored runs (`planted_set`, `planted_entry`; drift, second-order part −1.41 ε², the planted B0, M from P4's form at the true state at 1e-3), through `ref_read`, the V3
  fits over the 14 (p8 dropped as e12) and D at the six pairs of the new grid. Expected: an independent implementation (`planted_truth`'s root-found departure and interpolated rows, normal equations) agrees to 1e-6 (#323's PL2 bar);
  its largest D is printed so that the test is not vacuous (must exceed 1e-5).

### Mutations (names declared here; the effect of each is computed in step 2 and written into the section "Controls and mutations")

`sub_off` (no V3 subtraction in the fits and predictions), `b0_stale` (B0's offsets at 1e-3 for every ε), `fit_fixed` (the ε = 1e-2 fit for every reading), `sign_flip` (D = pred_a − pred_b), `keep_e12` (fit over the fifteen),
`m0_shift` (M₀ = 0.223095), `test_swap` (the M of N, X, Y rolled by one), `rd_eps_swap` (#323's reader reads 1e-2 at 1e-3), `rd_dep_eps` (reader's departure criterion × 10), `rms_scale` (rms × 10), `rho_signed` (ρ on the signed Δṙ_th'),
`rho_shuffle` (|Δṙ_th'| rolled by one member before ρ), `bar_spread` (S = 4.0e-5), `bar_factor` (factor 1), `bar_rho` (0.5), `no_abs` (|D| not taken in CR1), `pair_drop` (CR1 over five pairs, the last dropped).
Each is meant to fire the check its name aims at; the others it fires are listed from the computation, not from this guess.

### Limits written before the run

- One reading (the reference reading, ε = 1e-3 to 2e-2), h = 0.005, δ = 1e-8, D = 4; the fits are over the fourteen at each ε (the form's coefficients move with ε: #317), so D contains a coefficient part.
- Y1–Y3 were stored after #317 froze its fit; #317's block 4 had no Y.
- What is read from D is a description of the form along each member's own trajectory; it is not a cause of #305's miss (*conjecture* if stated as one).
