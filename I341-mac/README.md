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
