# I340-mac: e12's first-order mode, roundoff or a common offset of p*ₕ (#340), B = 0.1, D = 4

Machine: the coordinator's Mac (Apple M5), runner `negative-mass-mac-i340-me`, worktree `~/Source/negative-mass-i340` on
`wip/i340-first-order-mode`. Issue: https://github.com/nmoinvaz/negative-mass/issues/340. Python
`~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, at most two processes at nice 10. Code: `notes/wormhole_evolution/settled_mass_mode1.py`
(the measurement is #318's LIFE reimplemented from its formula, no import of `settled_mass_second.py`).

## Stage 0 (written 2026-11-28, before the planted run of record; one development run of the planted check preceded it)

**Measurement.** A pair is p₀ − δ (a, collapses) and p₀ + δ (b, expands), p₀ the centre. With D = p₀ − p_c the amplitudes of the unstable
mode are −(δ − D) and +(δ + D), so the later crossing times differ by dT = T_b − T_a = c(δ) − (1/λ) ln((δ + D)/(δ − D)), and
m1 = D/δ = −tanh(λ (dT − c(δ))/2). Two crossing pairs, read from `member.json`'s `cross_a`, `cross_b` (slice index × h/√2; the index's constant
offset cancels): pair 1 = e:2.0 − c:0.75, pair 2 = e:3.0 − c:0.5. λ and c(δ) (linear in log₁₀δ) are #318's: from the Mac's stored scan at the same h,
points e7, e8 (I266's pair), e9, e10; λ = ln 10 / (mean of the gains of T_a(c:0.75), T_b(e:2.0) per decade). **m1 of a pair is the mean of its two
crossing pairs' values** (each is also reported). Resolution: the crossing index is an integer, so one crossing time is quantized to h/√2
(0.0035 at h = 0.005, 0.0071 at h = 0.01), which is 0.0008 in m1 per pair at h = 0.005 (planted scatter below).

**Planted case (PL3), run first.** Crossing indices from the exact solution of x′ = λx + βx² + γx³ (λ = 1.1466, β = 0.10, γ = 0.30; quadrature of
du/(λ + βx + γx²), u = ln|x|, `scipy.integrate.quad`, which shares nothing with the estimator) for amplitudes −(δ − D), +(δ + D) at four levels
(a: 0.05, 0.02; b: 0.88, 1.85), the expansion side's time given a planted log-linear drift of dT per decade of δ (0.0071, 0.0046, #318's trends), a random
sub-step phase per crossing, the index = first slice at or past the level. The scan e7–e10 is planted with m1 = 0 and e11, e12 with m1 = D/δ,
m1 ∈ {−0.14, −0.045, 0, +0.045, +0.14} at e12, through the same `times` → `fit_scan` → `m1_of` as the real data, 16 phase seeds each.
**PL3 passes when** for every planted value and both crossing pairs the mean recovered m1 over the seeds is within 5 % of the planted value (0.002 for 0) and the
scatter over seeds is ≤ 0.004. Also computed, reported only: the bias of m1(e12) from a planted curvature of dT in log₁₀δ that the linear trend cannot see.
**R318** (also run first): this code's LIFE on the Mac's stored scan at h = 0.005 gives #318's printed λ = 1.1466, m1(e11) = +0.0020, +0.0000 and
m1(e12) = −0.0446, −0.0492 (parsed from `settled_mass_second_output.txt`) to 5e-5.

## Stage 1 (written 2026-11-28 after the planted run and before any m1 of #285's runs or of the shifted centres was computed)

What was read before this stage: #318's note and output (m1 of the Mac at e11, e12), and the p*ₕ of each realization of #285 (the inputs D_k, not m1).

**Part 1: #285's stored runs (the Windows laptop, surface-laptop-4; no new runs).** `runs/n<U>_s<S>/G_B0.1/h<H>/e<E>/member/` (U = 64, S = 1…8: eight ulp-noise
realizations; U = 0, S = 0: the laptop's noise-free run) are pairs centred on the **Mac's** p*ₕ (`I267-mac/runs/G_B0.1/h<H>/pstar/summary.json` `ps`);
`runs_self/…` the same realizations centred on **their own** bisected p*ₕ (`runs/n<U>_s<S>/G_B0.1/h<H>/pstar/summary.json` `ps`). E = 11, 12 (δ = 1e-E), H = 0.005, 0.01.
- D_k (in `runs/`) = ps(Mac) − ps(realization k), x_k = D_k/δ (convention of #318: D = centre − p_c, the realization's own p*ₕ standing for its p_c). In `runs_self/` D = 0 by construction.
- m1 of each pair by the Mac's λ and c(δ) at the same h (a const common to the realizations; differences between realizations need none).
- **DATA** (gating): all 2 sets × 9 realizations × 2 h × 2 δ pairs and the Mac's scan exist with the four crossing keys; each `runs/` pair's `ps` equals the Mac's and each `runs_self/` pair's
  equals the realization's own bisected p*ₕ; every bisection bracket is one step wide (5.7e-15); the Mac's h = 0.005 bracket is #318's [0.014860254854163483, 0.014860254854169168].
- **S1** (gating, the issue's): `runs/`, h = 0.005, δ = 1e-12, nine realizations: the OLS slope of m1 (mean of the two pairs) on x_k is in [0.8, 1.2]
  (the value #318's relation predicts is 1). Reported with it: the slope's standard error, the intercept, and the same for each crossing pair, the eight noisy realizations alone, and the other three (h, δ) panels
  (**S1c**, non-gating: at δ = 1e-11 and at h = 0.01 the signal D/δ ≤ 0.02 is below the quantization).
- **V12** (gating verdict, either outcome is a result): the roundoff reading holds when |m1(e12)| of the Mac (−0.0446 pair 1, −0.0492 pair 2, by R318) is within 2 sd₈ of 0 for **both** crossing pairs, sd₈ being the sample standard
  deviation (n − 1) of the eight noisy realizations' m1 of that crossing pair in `runs_self/`, h = 0.005, δ = 1e-12. It fails (not within roundoff: a common offset, or something else) otherwise.
  Reported with it (**ZERO**, **V12m**): the realizations' mean m1 against 0 (|mean| ≤ 2 sd₈/√8 says the zero of the const is right; if not, the verdict centred on that mean is also given), the nine-realization sd, the scaling of
  sd(m1)·δ between δ = 1e-12 and 1e-11 (a roundoff in p should give the same σ_D = sd·δ, **SCAL**, reported).

**Part 2: pairs run here.** h = 0.005, B = 0.1, δ = 1e-12 and 1e-11 (e = 12, 11), centre = the Mac's p*ₕ (`ps` = 0.014860254854166324) + s through `settled_mass_rn.py --noise=0 --seed=0 member` (a no-op wrapper of
`settled_mass_member.py`, which #285 used) with a pstar folder holding the shifted centre (`pstar_store/`). Shifts s: the issue's 0, −4e-14 (dh610's value), ±1e-14 and, because the issue's count
of five centres needs a fourth shifted one and its acceptance names "four shifted centres", +4e-14 (my reading, reported to the coordinator); and six more to resolve the slope against the
roundoff: ±1e-13, ±2e-13 with −7e-14, +7e-14 (the extended set; 22 runs at about 25 s). The effective shift is computed as the float centre minus the Mac's ps (exact rationals), not the nominal.
- **REP0** (gating): the pair at s = 0 (e12 and e11) equals the Mac's stored `I267-mac/runs/G_B0.1/h0.005/e12` and `e11` pairs, crossing indices and `locus.npz` arrays bit for bit.
- **P2** (gating, the issue's): at δ = 1e-12, at each of the four issue shifts (±1e-14, ±4e-14), m1(s) − m1(0) differs from s/δ by at most 20 % of |s/δ| (no floor). At δ = 1e-11 the same (**P2c**, reported: s/δ ≤ 0.004 is below the quantization).
- **P2S** (gating, mine): over all 11 centres at δ = 1e-12 the OLS slope of m1 on s/δ is in [0.8, 1.2]. At δ = 1e-11 reported (**P2Sc**).
- **P2n** (reported): with the noise: |m1(s) − m1(0) − s/δ| ≤ 2√2 sd₈, sd₈ the crossing pair's roundoff scatter from part 1 (`runs_self/`, same h, δ).
- **OFF** (reported, decides common offset against roundoff): the mean over the ten shifted centres of m1(s) − s/δ, Ô ± sd/√10. A common offset repeated across centres predicts Ô ≈ m1(0) (−0.045); roundoff predicts Ô ≈ 0 with the
  scatter of part 1. The verdict: *offset* if |Ô − m1(0)| ≤ 2 se and |Ô| > 2 se; *roundoff* if |Ô| ≤ 2 se; else *neither*. The issue's first acceptance read literally (**ISSUE**, reported): m1(s) at the other centres differs from m1(0)
  by more than 0.02 at two or more (roundoff), or within 0.01 at all (offset); and the same after subtracting s/δ.

**Mutations** (`--mutate=NAME`; each newly fires exactly its declared set; effects computed in development and written in stage 2 below before the runs of record):
`m1_sign`, `lam_off`, `trend_off`, `dt_swap`, `plant_scale`, `d_sign`, `own_perm`, `self_as_runs`, `run_miss`, `rep_off`, `centre_x2`, `v12_sd` and any added later (stage 2 lists them). A check that fails on the baseline cannot be newly fired; stage 2 says which.

## Run log

- Planted check and R318, development run 1 (before stage 0 was written): PL3 passed (worst error/tolerance 0.30, scatter ≤ 0.0025), R318 passed, curvature bias −6.3 per unit curvature.

## Stage 2 (written 2026-11-28 after the development runs and before the runs of record)

**What the development runs showed before this stage was written** (so the reader knows what was seen): `dev/analyze_part1.1.log` (part 1 on #285's stored runs, first code) and
`dev/analyze_dev.1.log`, `.2.log` (parts 1 and 2 on the development pairs `dev/runs_dev`, 22 pairs, rc 0, 42 s each). The stage 1 criteria were not changed. The runs of record
(`runs/`, the same script `scripts/run_centres.sh`) are a second run of the same 22 pairs; REP0 compares only s = 0 with the Mac's stored I267 pairs, and the analysis of record
also reports whether `runs/` equals `dev/runs_dev` bit for bit (check **DEVREC**, added to the record analysis, gating).

**Added after the first development run of part 1 (not in stage 1; none changes a stage 1 criterion):**
- **PL4** (gating, planted): S1's code on planted data with the real offsets x_k (m1 = x_k, 0, −x_k plus noise of sd 0.005): slope +1 inside [0.8, 1.2], slope 0 and −1 outside. Needed because S1 fails on the baseline and so no mutation can newly fire it.
- **POWER** (reported): the chance that S1's window holds for the real x_k and the roundoff scatter sd₈, for true slope 1 and 0 (20000 draws).
- **PAIRED** and **CORR** (post hoc, reported, gate nothing): m1(runs) − m1(runs_self) of the same realization against x_k (the two pairs share the realization's data noise); and the correlation of a realization's
  effective offset D_eff = m1 δ at δ = 1e-12 and 1e-11 in `runs_self/`.
- The analysis runs PL3 and R318 as well, so one log holds every check. Mutation `s_sign` added.

**Development result that bears on how to read S1 and P2** (stated here, not a change of criteria): S1 fails on the baseline (slope −0.05 ± 0.87 at h = 0.005, δ = 1e-12; the roundoff scatter 0.0875 is
larger than the offsets D_k/δ, which span −0.10 to −0.19), and P2 fails on the baseline (the roundoff scatter of the Mac's pairs, 0.03, exceeds 20 % of s/δ = 0.002 to 0.008). A check that fails on the baseline cannot be newly fired by a mutation; PL4 shows S1's code can pass.
`P2S` passes (slope 0.856 ± 0.095 over the 11 centres), `V12` passes (−0.0446, −0.0492 are 0.5 sd₈ from 0), and `OFF` reads roundoff at e12.

**Mutations and their effects, computed on the development pairs** (`dev/mut/<name>.1.log`; the second pass with the declared sets, `dev/mut/<name>.2.log`, is 13 of 13 MATCH).
"Newly fires" excludes what fails on the baseline: S1, S1c-h0.005-e11, S1c-h0.01-e11, S1c-h0.01-e12, P2, P2c.

| mutation | what it does | newly fires |
|---|---|---|
| `m1_sign` | flips the sign of m1 | R318, PL3, PAIRED, P2S, P2Sc |
| `lam_off` | λ × 0.5 | R318, PL3, PAIRED, P2S, P2Sc |
| `trend_off` | c(δ) = dT(e10), no trend | R318, PL3, ZERO |
| `dt_swap` | dT1 = T_b(e:3.0) − T_a(c:0.5) (levels crossed) | R318 |
| `plant_scale` | plants 1.2 × D, expects the unscaled m1 | PL3 |
| `d_sign` | flips the sign of D_k | PAIRED, PL4 |
| `own_perm` | gives each realization its neighbour's D_k | PAIRED, PL4 |
| `self_as_runs` | reads `runs_self` pairs as the `runs` set | DATA |
| `run_miss` | one realization's directory missing | DATA |
| `v12_sd` | sd₈ × 0.25 in V12 | V12 |
| `rep_off` | compares s = 0 e12 with the stored e11 | REP0 |
| `centre_x2` | predicts 2 s/δ | P2S, P2Sc |
| `s_sign` | flips the sign of s | P2S, P2Sc |

Planted-only mutations (`planted` command, `dev/planted_mut_*.1.log`): `m1_sign`, `lam_off`, `trend_off` fire R318 and PL3, `dt_swap` R318, `plant_scale` PL3.

**Open points reported to the coordinator:** (1) the issue's "five centres" lists four distinct ones (0, −4e-14, ±1e-14); I added +4e-14. (2) The extended centres (±7e-14, ±1e-13, ±2e-13) are mine.

## Stage 3: runs of record and results (2026-11-28)

- **Runs of record:** `scripts/run_centres.sh $RAW/runs` (log `logs/run_centres.1.log`), 22 pairs, 22 of 22 rc 0, about 42 s each (two at a time, nice 10, the Mac under load), `runs/centres_done`.
  The planted check: `logs/planted.1.log` (rc 0). The analysis of record: `record/analyze_record.1.log` (rc 1: 23 checks, 12 reported, **gating S1 and P2 fail**, both as seen in development and stated in stage 2). Mutations of record: `record/mut/<name>.1.log`, 13 of 13 MATCH.
  The figure: `scripts/graph_mode1.py` → `mode1.svg` (`record/graph.2.log`; `graph.1.log` is the first drawing at an earlier code commit, kept).
- **Checks:** PL3, PL4, R318, DATA, RUNS2, REP0, DEVREC, V12, P2S pass; S1 and P2 fail. Reported: S1c (all four fail), P2c fails, ZERO, V12m, SCAL, PAIRED, CORR, P2n, P2Sc, P2nc pass.
- **Results:** V12 met (roundoff): the Mac's e12 m1 −0.0446, −0.0492 are 0.51, 0.56 sd₈ from 0 (sd₈ = 0.0875, σ_D = 8.8e-14). OFF at δ = 1e-12: the ten shifted centres' common offset −0.0102 ± 0.0107 (roundoff); at 1e-11 −0.0027 ± 0.0009 (neither: inside the const's extrapolation error).
  P2S slope +0.856 ± 0.095 (+0.814 ± 0.070 at 1e-11). S1 slope −0.051 ± 0.868 (probability 0.21 that its window holds for a true slope of 1). Post hoc: PAIRED slope +1.031 ± 0.381; D_eff correlation 0.914 (h = 0.005), 0.936 (h = 0.01).
- **Discrepancies:** the slope of m1 on s/δ is 0.81 to 0.86, not 1 (cause unknown); the issue's "five centres" list four.
- **Not changed after seeing data:** every criterion of stages 1 and 2. Added after the first development run of part 1 and declared in stage 2: PL4, POWER, PAIRED, CORR, DEVREC, `s_sign`.
- **Mistakes of mine:** none that changed a result. Stage 2 says "the second pass … 13 of 13 MATCH" for the development mutations, which was written after the second pass and is true; stage 0 says the planted run of record was preceded by one development run (it was).
