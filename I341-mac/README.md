# I341-mac: the settled-mass members with the pair's first-order mode projected out (#341), B = 0.1, D = 4

Machine: the coordinator's Mac (Apple M5), runner `negative-mass-mac-i341-me`, worktree `~/Source/negative-mass-i341` on
`wip/i341-mode-projected`. Issue: https://github.com/nmoinvaz/negative-mass/issues/341. Python
`~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, at most two processes at nice 10. Code:
`notes/wormhole_evolution/settled_mass_projected.py` (imports #340's measurement of m1 from `settled_mass_mode1.py`, #343's fit
and #296's readings from `settled_mass_refit24.py`, `settled_mass_eps_scan.py`, `settled_mass_b.py`, `settled_mass_eps.py`; from
`settled_mass_second.py` only the parse of #296's printed numbers; the sided planted pair is built here from `settled_mass_member.py`'s planted trajectory).

## Stage 0 (written 2026-11-28, before the planted run of record; three development runs of the planted checks preceded it)

**What is read before this stage** (so the reader knows what was seen): #318's mode-effect model (per unit m1 at e12, eps = 1e-2: δr_th = +1.04e-2,
δṙ_th = +1.23e-2, δγ₁ = −3.8e-4, the speed term 73 % of the shift of the form's residual S = −8.68e-3); #340's m1 (reproduced here from its code: e11 +0.00203 and
0.0, e12 −0.04456 and −0.04921, mean −0.04689; e7–e10 ≤ 8e-4 in magnitude); #343's printed misses and #285's roundoff scatter of e12's P4 residual (9.6e-5 at
h = 0.005, 7.0e-5 at h = 0.01); #296's printed fifteen at eps = 1e-2 (a, b, c) = +0.240502, +0.034453, +0.510037 and e12's in-sample +374e-6.
**No projected reading of the real e11 or e12 has been computed** (the code refuses one in the development partition, `--part=dev`).

**The reading** (`read_proj`). The pair's mean is tuned + m1 odd, odd = (r_b − r_a)/2, m1 = D/δ (#318, #340). Writing w_a = (1 + m1)/2, w_b = (1 − m1)/2, the tuned member is
w_a a + w_b b, exactly for what is linear in the mode:
- the locus r_tuned = w_a r_a + w_b r_b and τ_tuned = w_a τ_a + w_b τ_b: the departure time (where |odd|/r_tuned = eps, `departure_time`, as #266's reader) and
  the throat's speed ṙ_th (`rdot_local` on the weighted locus, interpolated at the departure time on the mean-t axis);
- the rows' throat radius r_th = r_th(mean) − m1 (r_th(mean) − r_th(a)), then interpolated linearly in t between the 0.5-spaced rows (exact);
- the rows' profile parameter s = s(mean) − m1 (s(mean) − s(a)), each s from the stored profile by #225's fit at that row's own throat radius (`tl.fit_asym`), γ₁ = s/√(1 − s²) (first order in m1:
  the fit is not linear in the throat radius). **m1 is the mean of the two crossing pairs' values from #340's measurement**, e11 and e12 only (the other 22 members: m1 = 0).
With m1 = 0 the reading is `es.ref_read` bit for bit (**PROJ0**, gating: the weights are 0.5, an exact multiplication).
The fit is #296's: y = M/r_th − M₀ = aγ₁ + bγ₁² + c ṙ_th, M₀ = 0.223086, plain least squares, V3 (B = 0's r_th − 1 and ṙ_th at the same eps subtracted), the fifteen of #295 (B0.025, B0.05, B0.1,
B0.125, e7, e9, e10, e11, e12, W1–3, C1–3), M = the plateau of the chain (unprojected: the chain's plateau is a settled value of the run, not a locus).

**The planted case** (`planted_sided`, run first). #318's planted pair (`planted_traj`: mean throat r_t, odd part q = 1.6e-2 δ e^{1.15 t} r_t, second-order shift K eps² r_t with K = −1.41 (#318's PL1), τ = 0.97 t, rows every 0.5 in t from
the exact static member `tl.member_M` of the stored radial points) extended with the collapse side: the mean's r_th = r_t + K (q/r_t)² r_t + m1 q, r_th(a) = r_th(mean) − q, s(mean) = s₀ + m1 ds,
s(a) = s(mean) − ds, ds = −0.038 q/r_t (so δγ₁ = −3.8e-4 per unit m1 at eps = 1e-2, #318's model). The mode and its sides are planted by the formulas above, not read from a run. δ = 1e-12, eps = 1e-2.
- **PLP0** (gating): the profile fit of the planted rows (every sixth row, mean and collapse side) returns the planted s to 1e-8.
- **PLP1** (gating): planted m1 ∈ {−0.14, −0.05, −0.045, +0.045, +0.05, +0.14}. The unprojected reading's shifts of r_th, ṙ_th, γ₁ against the reading with m1 = 0 equal an analytic model
  (`planted_model`, from the planted formulas, independent of the reader) to 5 % each, and the projection with m1 supplied removes each shift to 5 %, and the form's residual S (with #296's fifteen's coefficients) to 5 %.
- **PLP2** (gating, the issue's first criterion): planted m1 ∈ {−0.14, −0.045, +0.045, +0.14} through the chain: crossing times planted from the exact solution of #340's PL3 (scan e7–e10 with m1 = 0, e12 with m1, 16 random sub-step phases),
  #340's measurement, then the projection with the measured m1. **The planted m1 is recovered to 5 %** in the mean over phases, the scatter of one measurement ≤ 0.004 (#340's PL3 bar), and the mean remainder of
  the mode's effect on S ≤ 5 % of the unprojected effect.
- **PLREC0, PLREC_U, PLREC2, PLREC3** (gating): the planted record. The fifteen's V3 readings of eps = 1e-2 are the real ones, e12's replaced by the planted pair's reading without the mode; the plateau M of each is
  the exact law r_th (M₀ + aγ₁ + bγ₁² + c ṙ_th) with #296's fifteen's (a, b, c) at that reading. The fit returns the law (PLREC0: in-sample errors ≤ 1e-12). With the mode (m1 = −0.047, +0.047, −0.14) planted in e12's reading
  and **not** projected, e12's in-sample error exceeds 6e-5 and the change of the fourteen's in-sample errors exceeds 5e-6 (PLREC_U: the plant bites). Projected with m1 supplied, e12's in-sample error is ≤ 6e-5 (PLREC2) and the
  fourteen's change ≤ 5e-6 (PLREC3). These are the functions of the record's ACC2 and ACC3.
- **PLREC_N** (reported, gates nothing): the same with m1 = −0.047 measured through the chain (16 phases): e12's in-sample error rms and the fourteen's largest change.

## Run log

- Planted checks, development runs 1 and 2 (`dev/planted_dev.1.log`, `.2.log`): crashed (a root bracket of the analytic model, a tuple returned by #296's parser). Run 3 (`dev/planted_dev.3.log`, rc 0, 101 s): all nine pass.
  PLP1 worst unprojected-vs-model 3.7 % (ṙ_th: the model's d(m1 q)/dτ is the planted odd part's derivative over 0.97, `rdot_local`'s is the code's), worst projected remainder 1.4e-9. PLP2: recovered m1
  −0.1401, −0.0452, +0.0451, +0.1403 (errors 0.1–0.5 %, sd of one measurement ≤ 0.0017), S unprojected +1.23e-3, +3.96e-4, −3.97e-4, −1.24e-3 → mean projected −6.6e-7, −1.9e-6, +6.9e-7, +2.7e-6.
  PLREC: with the mode unprojected e12's in-sample error is +3.52e-4 (m1 = −0.047), −2.57e-4 (+0.047), +5.09e-4 (−0.14) (e12's real in-sample is +374e-6 in the fifteen) and the fourteen's change reaches 7.3e-5, 1.2e-4, 2.8e-4; projected,
  both ≤ 8e-15. PLREC_N (m1 measured): e12's in-sample rms 1.2e-5, max 2.5e-5; **the fourteen's largest change over the phases is 6.7e-6, above the 5e-6 bar**: the measurement noise of m1 alone (sd 0.0016) can reach the
  bar of the second criterion.
- Baseline development analysis of the whole script (`dev/analyze_dev.1.log`, `.2.log`): the first has REP343 failing at 1.1e-7, because I assumed #343's printed misses (3 significant digits) to 5e-8; the tolerance is
  half a unit of each printed last digit (as #296's parser's `pnum`). The second (rc 0, 119 s) passes all 12; REP343's largest difference is 0.98 of a half-unit, at the edge of the rounding.
- Development sweep 2 (`dev/mut/*.2.log`, `rc.2.txt`): started on an earlier module, stopped after two complete runs (m1_sign, plant_scale; m1_half and plant_kappa partial) to add REP296V3, T1V3/T2V3, ACC3c and the
  dry-run partition. Kept, not used.
- Development baseline 3 (`dev/analyze_dev.3.log`, rc 0, 159 s): 13 checks pass. Sweep 3 (`dev/mut/*.3.log`, `rc.3.txt`, 22 mutations, effects computed; every one DIFFERENT against the empty declaration, as intended;
  `locus_off` fires nothing). Sweep 4 (`dev/analyze_dev.4.log` rc 0, 150 s; `dev/mut/*.4.log`, `rc.4.txt`): the declared effects in `MUTATIONS`, **22 of 22 MATCH, all rc 0**, module commit 04a0efe.
- Dry runs of the record path with m1 = 0 for both pairs (`dev/dryrun.1.log`, `dev/dryrun.2.log` with the post hoc print of the locus weights; rc 1, 359 s): 21 checks, ACC2 and ACC3 fail as they must when nothing
  is projected (e12 +386e-6 in the fifteen, the fourteen's change 7.69e-5 at e11), T1V3 fails (7.76e-5, as #296 printed), the reproductions pass.

## Stage 1: the mutations and their computed effects (written 2026-11-28, after the development sweeps)

Every check can be broken on purpose: `settled_mass_projected.py analyze --part=dev --mutate=NAME --baseline=dev/analyze_dev.4.log` runs the whole script with one input broken and prints the set of checks it
newly fails, against the declared set (`MATCH` or `DIFFERENT`; the exit code is 1 for DIFFERENT). The effects below were **computed first** in a sweep of the unmutated-declaration module
(`dev/mut/<name>.3.log`, baseline `dev/analyze_dev.3.log`, 22 runs, every one DIFFERENT because nothing was declared yet) and declared in `MUTATIONS` afterwards; the verification sweep
(`dev/mut/<name>.4.log`, baseline `dev/analyze_dev.4.log`) reports MATCH for all 22. Reported checks (PLREC_N) count as fired.

| mutation | what it breaks | newly fails |
|---|---|---|
| `m1_sign` | m1 → −m1 in every part of the reading | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `m1_half` | m1 → m1/2 | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `proj_off` | no projection (m1 = 0) | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `rdot_off` | the speed's weights not projected | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `rows_off` | r_th of the rows not projected | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `w_swap` | the weights w_a, w_b exchanged | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `plant_scale` | planted m1 × 1.2, the reading takes the nominal | PLP1, PLP2, PLREC2, PLREC3, PLREC_N |
| `s_off` | s of the rows not projected | PLP1 |
| `s_sign` | s projected with the opposite sign | PLP1, PLREC3 |
| `plant_kappa` | the planted odd part of s × 1.2 | PLP1 |
| `s_fit_radius` | the profile fit at 1.001 × the throat radius | PLP0, PROJ0 |
| `w_bias` | the locus weights biased by 1e-9 | PROJ0 |
| `m1_trend_off` | #340's calibration without its trend in log δ | PLP2 |
| `m1_lam_off` | #340's growth rate λ halved | PLP2, PLREC_N |
| `m1_plant_scale` | the chain's planted crossing-time offset × 1.2 | PLP2, PLREC_N |
| `plant_off` | the planted record without its mode | PLREC2, PLREC3, PLREC_N, PLREC_U |
| `plateau_kick` | one plateau M of the planted record off by 1e-4 | PLREC0 |
| `cfg_off` | e12's bar 7e-5 instead of 6e-5 | CFG |
| `rep15_drop` | B0.05 dropped from the fifteen | REP15 |
| `rep343_ref` | #343's table read as REF, not REF-V3 | REP343 |
| `rep296_ref` | #296's T1, T2 read as REF, not REF-V3 | REP296V3 |
| `locus_off` | the locus weights (the departure time) not projected | **nothing: blind** |

- **Blind spots, stated.** `locus_off` moves the departure time by about m1 ε (4e-4 in t at e12), below every bar of the planted checks; the record prints its real effect (post hoc, below). The weights of τ (the speed's
  clock) are not exercised by the plant either (its two sides share τ); the record prints the speed with τ weighted and unweighted. `s_off` is detected by PLP1's per-quantity check only (γ₁ is about 1 % of the
  form's shift). The first-order s correction is checked against the plant's formula, which is the formula it implements; PLP0 checks the fit, not the physics.
- **ACC2 and ACC3** act on the real e11 and e12 with m1 ≠ 0, which the development partition refuses to read, so they are not in the sweep. Their mutation effects are declared equal to PLREC2's and PLREC3's, the same
  functions (`acc_eval`) on the planted record, whose mutations are in the table. After the record, the effect of the reading's mutations on ACC2 and ACC3 themselves is reported (not declared).
- **A dry run** (`--part=dryrun`: the record's code path with m1 = 0 for both pairs, `dev/dryrun.1.log` and `.2.log`) was made before this stage. As expected, ACC2, ACC3 and T1V3 fail in it, since nothing is projected: it
  shows the criteria can fail on the real members.

## Stage 2: criteria declared (written 2026-11-28, before the record run)

**What was and was not read.** The real projected e11 and e12 readings have not been computed: the development partition refuses them, and the dry run
(`--part=dryrun`, `dev/dryrun.1.log`) takes m1 = 0 for both, so it prints only unprojected numbers that #296 and #343 already printed (the fifteen's REF-V3 in-sample errors, e12 +386e-6; T1 7.76e-5 and
T2 3.65e-5; the 19-outside-delta misses, e12 +1.49e-4 at 1e-3 and +4.61e-4 at 1e-2). It also showed one number that bears on the third criterion: with e12 in the fifteen *unprojected*,
the fourteen's in-sample errors differ from the fourteen-alone fit by up to 7.69e-5 (e11). m1 itself is #340's: e11 +0.00203 and 0.0, e12 −0.04456 and −0.04921.

**Predictions (made before the record; the model is #318's, at ε = 1e-2).** The shift of the form's residual per unit m1 at e12 is S = −8.68e-3, so removing m1 = −0.0469 moves e12's residual by about +4.1e-4. Added to the
unprojected in-sample error (+386e-6 under V3) that leaves about −2e-5 to −3e-5, ± 3e-5 (the model's own scatter), before the refit moves the coefficients. So ACC2 is expected to pass, narrowly. e11 (m1 = +0.001)
shifts by about 9e-6 on its own, so the reading of "change" as unprojected-against-projected (ACC3b) is expected to fail on e11 alone. The gating reading (ACC3) is not predicted; the plant's measurement noise
of m1 alone (sd 0.0016) gives a largest change of 6.7e-6 (PLREC_N), above the 5e-6 bar, and a nonzero residual of e12 pulls the fourteen further.

**The record** (`analyze --part=record --raw=RAW/record`; refuses to start unless this README with the line "Stage 2: criteria declared" is committed and pushed). It repeats every check of the development run,
then reads e11 and e12 with m1 = the mean of each pair's two crossing-pair measurements (#340's code), at ε = 1e-2 (and 1e-3 for T3).

Gating (the exit code is non-zero if any fails; a failure is the result and no threshold is changed):
- CFG, PLP0, PLP1, PLP2, PLREC0, PLREC_U, PLREC2, PLREC3, PROJ0, REP15, REP343, REP296V3: as in Stage 0 and the table above. REP296V3 is the reproduction of #296's printed T1 7.76e-5 and T2 3.65e-5 under V3.
- **ACC2** (the issue's second criterion, first half): e12's in-sample error in the fifteen's refit at ε = 1e-2 (REF-V3, P4, M₀ = 0.223086), e11 and e12 projected, is ≤ 6e-5.
- **ACC3** (second half): "the other fourteen change by ≤ 5e-6" is read as: the fourteen's in-sample errors in the fifteen's fit (e12 projected) differ from their in-sample errors in the fit of the fourteen alone
  (e12 left out) by ≤ 5e-6 each, the effect of bringing e12 back. The issue is ambiguous; the two other readings are reported below, and the ambiguity is flagged in the closing comment.
- The first criterion, **the planted m1 recovered to 5 %**, is PLP2 (gating, run first and posted).

Reported, gate nothing (printed with the same `[pass]/[FAIL]` marks):
- **ACC3b**: the fourteen's in-sample errors change by ≤ 5e-6 between the unprojected fifteen and the projected fifteen.
- **ACC3c**: the fourteen's readings change the fifteen's prediction by ≤ 5e-6 (only e11's reading changes; the other thirteen are bit-identical, PROJ0).
- **T1V3, T2V3**: #296's T1 (fit the nine of #267, predict #283's six) and T2 (fit the fifteen, predict #295's three), V3 at ε = 1e-2, with e11 and e12 projected: max |M − pred| ≤ 6e-5.
  Printed unprojected 7.76e-5 and 3.65e-5. The issue's "Why" says the fit without e12 passes T1 and T2 at 2e-5 and with it fails at 8e-5.
- **T3_0.001, T3_0.01** (the coordinator's #343 task 3): the 19 outside the δ route predict e7, e9, e10, e11, e12, V3, with e11 and e12 projected, at ε = 1e-3 and 1e-2; e12's miss against
  #285's roundoff scatter of e12's P4 residual, 9.6e-5 (h = 0.005). Unprojected #343 misses at 1e-3: −2.59e-5, +3.40e-5, +6.19e-5, +8.67e-5, +1.49e-4.
- **PLREC_N**: the planted record with m1 = −0.047 measured through the chain.

Post hoc (printed, gates nothing; declared here): e12's in-sample error and its leave-δ-out miss against the m1 projected out (0, each crossing pair's, the mean, twice the mean, −0.02, −0.07, −0.10) and the m1 at
which e12's in-sample error vanishes; the speed read with τ unweighted (the plant does not exercise the τ weights, see the blind spots above), the departure time with the locus weighted and unweighted (`locus_off`'s real effect); e12's
in-sample error at the other ε of #296's grid. Not done: the WJ reading is not projected; the chain's plateau M of e11 and e12 is unprojected (a settled value of the run, not a locus).

**Reading the verdict.** m1(e12) is within 0.5 sd of 0 of the realizations' scatter (#340, sd 0.0875 at δ = 1e-12), so a pass of ACC2 says the projection removes the offset of this realization; it does not say the
settled-mass form holds at δ = 1e-12 in general. Neither does a fail say it does not: it says this realization's offset is not (all of) the first-order mode.

## Stage 3: the record and after (written 2026-11-28, after the runs)

- **Record:** `record/analyze_record.1.log` (module 04a0efe, exit 0, 563 s): 21 checks, 7 reported, 0 gating failures; ACC2 +1.96e-6, ACC3 8.5e-7 (met); ACC3b 8.18e-5 and ACC3c (e11 −9.5e-6) and T3_0.001 (e12 +9.76e-5)
  fail, reported; T1V3 2.40e-5, T2V3 2.05e-6, T3_0.01 e12 +4.69e-5. `record/projected_data.json` holds the table behind the graph. m1(e11) +0.00101, m1(e12) −0.04689.
- **Prediction against result** (Stage 2 predicted ACC3b to fail on e11's shift alone, 9e-6): it fails at 8.18e-5, mostly the fourteen's refit moving when e12's unprojected pull (7.69e-5, seen in the dry run) is removed.
- **Reading mutations on the record** (reported, not declared; `scripts/run_record_mutations.sh 1`, `record_mut/<name>.1.log`, `rc.1.txt`): `m1_sign` (rc 1), `m1_half` (rc 1), `rdot_off` (rc 1) fire ACC2 and ACC3; their
  extra newly fired reported checks (T1V3, T2V3, T3_0.01) are outside the declared sets, hence DIFFERENT. `s_off` (rc 0, MATCH) fires PLP1 only: ACC2 −1.01e-6, ACC3 4.4e-7.
- **Graph:** `projected.svg`, `scripts/graph_projected.py` (off-scale points drawn at the plot edge and labeled).
- **Note:** `notes/wormhole_evolution/settled_mass_projected.md` and its output, negative-mass branch `wip/i341-mode-projected` at 2df0e53.
