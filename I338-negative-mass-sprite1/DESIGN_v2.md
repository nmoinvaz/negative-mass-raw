## 1. Design (written before any run of record; copy in `~/out338/DESIGN.md`)

**Question.** #301's T8 reads three things off the classes of #248 evolved through the Kruskal solver: Θ_gen(s) = −r_S c₁ on the slice, δr(S) = c₁ of the horizon fit, and δM_ADM of the cut extensions = κ r_S c₁.
It ran at c = −1, −1.5, −0.3 and Schwarzschild. #310 ran the exact static mode through the solver (T7) at the five members c = −10, −3, −0.5, −0.1, −0.01 with the anchor ρ_c = ρ_h + 1, not the classes.
This task runs A0, A1R, A1L and G at the five.

**Acceptance of the issue, unchanged.** For each member and class, relative to max(|c₁|, 1e-5) (the scale of #301):

| id | quantity | bar |
|---|---|---|
| `T8th[c class]` | max over s = −0.03 … 1.9 of \|Θ_gen(s) + r_S c₁\| / (r_S · scale) | 1e-6 |
| `T8S[c class]` | \|δr(S) − c₁\| / scale | 1e-6 |
| `T8M[c class]` | max over the cuts s = 1.0, 1.9, −0.03 of \|δM − κ r_S c₁\| / (κ r_S · scale) | 1e-6 |

c₁ is the horizon fit, the readings are Richardson of h = 0.00125, 0.000625 (the ladder 0.005, 0.0025, 0.00125, 0.000625 is run), amplitude 1e-3, corner (V₀, U₀) = (−0.05, −2), rectangle V ∈ [−0.05, 3], U ∈ [−2, 0.06].
These are the formulas of `static_c1_members.check_T8`, which is also run as it stands (id `T8[c]`, all classes in one line). `T8agree[c]` requires the two verdicts to be equal.
No bar is changed. A (member, class) that fails stays failed in the run of record; a diagnostic run (ladder 0.0025 … 0.0003125) may follow and is reported apart.

**What is imported, unchanged** (no file is edited): `static_c1_members` (members, classes, `class_summary`, `check_T7`, `check_T8`, `kruskal_readings`), `static_c1_all` (`Ellis2`, `KChartRc`, `anchor_of`, `set_chart`, `check_C0`, `check_T7`).
The driver adds: the node cache, the controls, the node-range chart check, the per-quantity ids, the mutations.

**Anchor and the classes.** The classes are data on the rays U = U₀ and V = V₀ of the Kruskal chart, whose normalization Π(ρ_c) = 1 is the anchor. With ρ_c = ρ_h + 1 instead of 1 the data are another datum of the same family (Π → λΠ rescales V, U).
The values of c₁ at the five are therefore not comparable with #301's at other anchors; the identity is a statement about each run. The controls use #301's chart (anchor ρ = 1) so that they reproduce its numbers.

**Stages, in order; a failing stage stops the run** (`check` exits 2 at the first failing stage; `--keep-going` is for the mutation runs).

1. **`control`: #301's members through the driver.** T8 at c = −1.5, −0.3 and Schwarzschild with #301's stock chart (anchor ρ = 1, `hs.kchart`), the members of `static_c1_members.member`.
   `K8[c]` compares with the values printed in `static_c1_members_output.txt` (c₁, κ r_S c₁, the three deviations, G included) and in the table of `static_c1_members.md` (c₂ of A0, A1R, A1L). Pass rules, written now:
   - c₁ and κ r_S c₁ of A0, A1R, A1L: to the printed 8 digits (|Δ| ≤ one half unit of the last printed digit, relative 4.2e-8 at worst).
   - c₂: to its printed 4 digits when |c₂| ≥ 1e-6; otherwise |c₂| ≤ 1e-9 (the Schwarzschild A1L value 1e-15 is a roundoff).
   - G: c₁ and κ r_S c₁ within 2% (they are a truncation seed of 1e-12 … 1e-14).
   - The three deviations: when the printed value is ≥ 1e-8 (truncation-level), to the printed 2 digits (±1 in the last); when it is below 1e-8 (roundoff-level, machine dependent: #310's review found 1.9e-10 against 1.2e-10 between two machines), ≤ max(10 × printed, 1e-9).
   - `T8[c]` itself passes (the bars of #301).
   A control that fires on these data stops the work until the cause is known.
2. **`chart`: every node the classes reach is inside the table, and the table is right there.** The nodes have Π = −V U ∈ [−0.18, 6] (V U ≤ 0.18 for U > 0; V = 3, U = −2 gives 6), and the slice reads s ≤ 1.9 (Π = s² ≤ 3.61); the tail beyond a cut is an ODE in ρ, not the chart.
   - `C0[c]`: #310's C0 as it stands (ρ(Π) against the mpmath quadrature of d ln Π/dρ = 2κ/A at Π = 1e-4 … 1e12, bar 1e-9, relative in ρ − ρ_h).
   - `CN[c]` (new): (i) the table range [ρ_lo, ρ_hi] of the chart, from its parameters, contains ρ(Π) at Π = −0.18 and Π = 6, each with a margin of at least 0.5 in ρ; (ii) ρ(Π) of the chart against mpmath at Π = −0.18, −0.1, −0.01, 0.003, 0.01, 0.1, 0.5, 1, 2, 3.61, 6,
     bar 1e-9 relative in |ρ − ρ_h|. The reference extends C0's: ln|Π| = ln|δ/δ_c| + ∫_{ρ_c}^{ρ}(2κ/A − 1/(r − ρ_h)) dr is regular through ρ_h, so Π < 0 (inside the horizon) is read with the same integral (40 digits, Newton in ρ).
   #310's `chart_short` is not used: it does not fire where the data lie at Π ≤ 6. The mutation here is `chart_clip` (below).
3. **`plant`: the exact static mode as ray data** (#310's T7, amplitude 2e-3) through the same driver at each of the five. `T7[c]` is #310's check as it stands (error/scale at the finest step ≤ 5e-2 with the last two ratios 4.0 ± 0.3; c₁ of the fit, δr(S), Θ_gen, δM of the cuts
   against the exact value and against κ r_S c₁, all ≤ 1e-6; c₂ ≤ 1e-6 c₁). `P7[c]` compares with the values printed in `static_c1_all_output.txt` (T7 lines): the four error/scale values within 1% each (truncation-level, ratio 4.00); the five relative errors ≤ max(10 × printed, 1e-9).
   The exact reference (c₁, δM per unit δL) is mpmath at 120 digits (#301 `exact_ref`); the mode, the chart and the solver are the code under test.
4. **`classes`: the new members.** For each of the five, with the chart `KChartRc`, ρ_c = ρ_h + 1, and each class A0, A1R, A1L, G: the ids of the acceptance table, `T8[c]`, `T8agree[c]`, and `CF[c]` (below). Members c = −10 and −3 have ρ_h > 1 (the stock chart cannot be built there: #337, not part of this task).
   For G, |c₁| < 1e-5, so the bars are absolute: 1e-6 × 1e-5 = 1e-11 (times r_S in Θ and κ r_S in δM).

**Node cache.** The readings of a march use U at a few nodes only: the horizon column U[0, :, i_h], and for each s of the slice list and the three cuts the five nodes (j + k, i − k), k = −2 … 2, of the three components (the 4th-order derivative along the slice).
The driver stores these in `cache/` (`.npz`, a few tens of kB per (member, class, h)) and the readings are made from them (`SparseU`, same indexing as the array). `CF[c]` requires the readings made from the cache of A0 at h = 0.005 to equal bit for bit
those made from the full array of a fresh march. Mutations that act on the readings (all of #301's `th_*`, `dm_noT`, `jump_off`, `xform_*`, `rs_one`, `kappa_off`) are run from the cache of the unmutated march; mutations that act on the march
(`mode_*`, `chart_clip`, `anchor1`) are run live. The cache of the runs of record is in the raw folder, so every mutation run can be reproduced from it.

**Mutations (`--mutate=NAME`), each run once at all five members and the controls; the declared fired set is written after its effect is computed in a development run (Sec. 1a), before the runs of record.**

| name | acts on | predicted to fire (before any run) |
|---|---|---|
| `rs_one` (#301) | r_S := 1 in κ r_S c₁ | `T8M`, `T8[c]`, `T8agree` silent, `K8`, `T7`, `P7`; `T8M` silent at G (c₁ ≈ 1e-12: the miss is 1e-7 of the scale) |
| `kappa_off` (#301) | κ → 1.01 κ in κ r_S c₁ | the same as `rs_one`, with G silent too |
| `th_noF`, `th_nophi`, `th_asign` (#301) | Θ_gen without the δF or δφ term, wrong sign | `T8th`, `T7`, `P7`, `K8`, `T8[c]`; `T8M` if the cut readings share the term |
| `dm_noT`, `jump_off`, `xform_p`, `xform_q` (#301) | the cut extension | `T8M`, `T8[c]`, `T7`, `P7`, `K8` |
| `mode_khat`, `mode_dF0` (#301) | the exact mode's ray data | `T7`, `P7` only (not `T8`, `K8`) |
| `s_shift` | δr(S) read one node (V = h) off the bifurcation surface in the classes | `T8S`, `T8[c]`; not `T7` (c₂ = 0 for the exact mode), not `T8th`, `T8M` |
| `row_nors` | the driver's own Θ row without r_S | `T8th` where r_S ≠ 1, `T8agree`; not `T8[c]` |
| `chart_clip` | the table of the chart ends at ρ_c (Π = 1) | `C0`, `CN` at the five; the classes may or may not fire (computed) |
| `anchor1` | anchor ρ_c = 1 as in #301 where ρ_h < 1 (c = −0.5, −0.1, −0.01; not buildable at −3, −10) | what #310's d1 run saw for T7: fails at c = −0.1 and −0.01; the classes are computed |
| `cf_nudge` | one cached node of the CF comparison + 1e-9 | `CF` only |
| `ctl_ref` | the printed reference of `K8` c₁ × (1 + 1e-6) | `K8` only |
| `plant_ref` | the printed `P7` errors × 1.03 | `P7` only |

`cf_nudge`, `ctl_ref`, `plant_ref` and `row_nors` are the mutations of the driver's own checks (`CF`, `K8`, `P7`, `T8agree`/`T8th`). The comparison of the fired sets of the stored logs with the declared ones is `static_c1_classes.py mutations DIR PREFIX`.

**What the checks share** (recorded, AGENTS.md). `T8`, `T8th`, `T8S`, `T8M` read three quantities of one march against each other and against κ, r_S of the member (closed forms checked at 40 digits in #310, T1x): they test the identity κ r_S c₁ = δM_ADM and Θ_gen(0) = −r_S c₁,
not a value of c₁. The slice code, the solver and the chart are shared by all three readings; `C0`, `CN` share only A(ρ) with the chart, and `K8`, `P7` compare with numbers printed by earlier runs of the same code on other machines (#301 on a Mac, #310 on a Pi).
`T7` and `P7` have an independent reference (mpmath at 120 digits).

**Process.** Control, then chart, then plant, then classes, one process per member in `run_all.sh` (raw folder), at most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, `NUMBA_CACHE_DIR` outside the worktree.

### 1a. Declared fired sets and development notes (written after development run d1, before the runs of record)

Development run d1 (raw `dev/`): the unmutated run passes all 19 checks at each of the five members (95 s each) and the three controls (15, 15, 12 checks). Each mutation was then run once at the three controls and the five members, all stages, `--keep-going`.
The fired sets of those logs are the `DECLARED` dictionary of `static_c1_classes.py` (`static_c1_classes.py mutations` compares a set of logs with it; 19 of 19 equal for d1 itself, which is a check of the bookkeeping only).
The effects, by id family (counts of ids), against the predictions of the table above:

| mutation | fired in d1 | against the prediction |
|---|---|---|
| `rs_one` | `T8M` 21 (A0, A1R, A1L at the five and at c = −1.5, −0.3), `T8` 7, `K8` 2, `T7` 5, `P7` 5 | as predicted; G and Schwarzschild silent (c₁ ≈ 1e-12; r_S = 1) |
| `kappa_off` | `T8M` 24 (the same and Schwarzschild), `T8` 8, `K8` 3, `T7` 5, `P7` 5 | as predicted; G silent |
| `th_noF`, `th_asign` | `T8th` 31 (all classes, G included), `T8` 8, `K8` 3, `T7` 5, `P7` 5 | `T8M` silent: the cut readings do not use the Θ term |
| `th_nophi` | the same without Schwarzschild: `T8th` 28, `T8` 7, `K8` 2 | Schwarzschild has no scalar |
| `dm_noT` | `T8M` 25, `T8` 8, `K8` 3, `T7` 5, `P7` 5 | G silent at all six members (c₁ ≈ 1e-12) |
| `jump_off`, `xform_p`, `xform_q` | `T8M` 31, `T8` 8, `K8` 3, `T7` 5, `P7` 5 | as predicted |
| `mode_khat`, `mode_dF0` | `T7` 5, `P7` 5 | as predicted: not `T8`, `K8` |
| `s_shift` | `T8S` 30, `T8` 8, `K8` 3 | as predicted; silent only at Schwarzschild A1L (c₂ = 1e-15: nothing changes along the horizon); `T7` silent |
| `row_nors` | `T8th` 21, `T8agree` 7, `K8` 2 | as predicted; `T8` of #301 silent |
| `chart_clip` | `C0` 5, `CN` 5, `T7` 5, `P7` 5, `T8` 5, `T8th`, `T8S`, `T8M` 20 each | the prediction left the classes open: all fire (CN: margin −2.43 at c = −10) |
| `anchor1` | c = −0.01: `T7`, `P7`, `T8`, and `T8th`, `T8S`, `T8M` at all four classes; c = −0.1: `T7`, `P7`; c = −0.5: `P7` | `T7` as #310's d1 saw (error/scale 7.1e+2, c₁ fit 0.71 at c = −0.01); the classes fail only at c = −0.01 (6.5e-2 of 1e-6 for A0) and pass at c = −0.1 (largest 9.8e-7, G, of 1e-6) and c = −0.5 |
| `cf_nudge` | `CF` 5 | as predicted |
| `ctl_ref` | `K8` 3 | as predicted |
| `plant_ref` | `P7` 5 | as predicted |

**Development discrepancy (a control that fired, and its cause).** In the first run of `CN` the chart's ρ(Π) at Π = −0.18, −0.1, −0.01 (inside the horizon) differed from the mpmath reference by 1.2e-5, 9.9e-6, 9.2e-6 at c = −0.5, while the exterior nodes agreed to 1e-13.
The work stopped there. The cause is the reference: g = 2κ/A − 1/(r − ρ_h) is regular at ρ_h, but the quadrature across ρ_h evaluates it at nodes within 1e-50 of ρ_h, where the two terms cancel to garbage (errors of order 1 times weights of the same order). Checked by putting the chart's ρ into the reference's own Π(ρ): −0.17986 against −0.18.
The reference now uses the Taylor series of A about ρ_h for |r − ρ_h| < 1e-3 (S2/S1, 24 terms, 60 digits); the same chart then agrees to 2.7e-14 at Π = −0.18. The chart was not changed and the bar (1e-9) was not touched. C0 (exterior only) was not affected.

Section 1 saved first (DESIGN_v1.md, 2026-12-24 19:47:19 UTC); section 1a added 2026-12-24T20:10:46Z after development run d1, before any run of record.
