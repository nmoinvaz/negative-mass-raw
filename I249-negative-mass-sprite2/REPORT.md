# #249 report: the radial recount with a horizon condition that admits every regular branch

## Answer

With the condition "Y e^{Wt} is smooth on the future horizon" the count is:

- the 19 members with c ≠ −1: unchanged (one mode each; largest |ΔW|/W = 2.1e-11 against `I212-rpi5`, bar 1e-9);
- c = −1: exactly one mode, W = κ = 2/π, with Y_∞ = Y_ref − Y_b/I₀ ∼ ρ^{1/2} at the horizon, and no other root on [0.01, 8];
- #223's zero-charge member (`bounce.py`): the same, rate W = 2/π = κ exactly (relative difference 0.0);
- #232's task 5: the 1D equation with M(x) as a source reproduces the corner-constant classes to 4.1e-5, 5.7e-5, 2.0e-5 of the running maximum (A0, A1R, A1L, h = 0.01; bar 2e-3; falling by 4 per halving of h).

Why the 19 are unchanged: the Y equation has horizon exponents n₀ ± w/2 (w = W/κ), n₀ = 0 at c ≠ −1 and 1 at c = −1. The outgoing branch carries (−U)^{n₀−w}, smooth only at n₀ = 1, w = 1, where the logarithm
obstruction ∝ w(1 − w) vanishes. At c ≠ −1 the outgoing branch diverges, so #212's u → 0 and the smooth condition coincide. This is *checked symbolically* (D1–D3); the 38 comparisons are a regression check of that, not an independent search.
The point W = κ is a jump of the admitted dimension (1 → 2), not a sign change, so a mismatch scan cannot see it. Caveat: smoothness of Y is not smoothness of the perturbation at S (#302).

c₂ of the eigenfunction (#248's slice functional): c₂ = √Π(1) = 1.5724331335 in #248's chart (Π(1) = 2.47254595936) for Y_∞ with unit ρ^{1/2} coefficient (1 in #262's chart); 2.645425169 for Y_∞(ρ = 1) = 1. Found to ≤ 8.9e-11 at three slices.

## Acceptance criteria

| criterion | result |
|---|---|
| 19 members c ≠ −1 unchanged to 1e-9 | pass: 38 of 38 (R1, R2), max 2.1e-11, same counts, admitted dimension 1 at every W tested |
| c = −1: regular solution at W = κ with Y ∼ ρ^{1/2}, no other root on [0.01, 8] | pass: d = 2 at W = κ (to 1e-15), 0 sign changes (min \|D\| 1.75e-2), Sturm 0, spectral 0 (R1, R2); ρ^{1/2} coefficient nonzero |
| #223 zero-charge member, rate against κ | pass: W = κ (0.0 relative), no other root on [1e-3, 8], decaying solution equals Y_∞ to 2.9e-12 |
| M(x) source reproduces A0, A1R, A1L to 2e-3 of max | pass: 4.1e-5, 5.7e-5, 2.0e-5 (h = 0.01); 1.0e-5, 1.4e-5, 5.0e-6 (h = 0.005); without M 0.32, 1.0, 1.75; pulse data 3.0e-5 |
| wrong-exponent mutation fires | pass: `exp_shift`, `exp_factor` fire D1, D2, N2 on the c = −1 count; 17 of 17 mutated runs exit 1 with the declared fired sets |
| #262: Y_∞ by quadrature vs shooting to 1e-20 | pass: 3.0e-35 (dps 40); b/a = −1/I₀ to 2.8e-36; I₀ = 1.01490360992840889212569369765 |
| #248: c₂ from the slice functional | done: values above |

## Commands (exit codes)

All from `notes/black_universe`, `nice -n 10 ~/venv/bin/python horizon_recount.py ...`, one thread, at most 4 processes; logs in `raw/I249-negative-mass-sprite2/runs`.

| command | exit |
|---|---|
| `derive`, `planted`, `yinf`, `bounce` | 0, 0, 0, 0 |
| `phase3 --h=0.01 --P=14`, `--h=0.005` | 0, 0 |
| `count c --res=R1`, `--res=R2` for 20 members (40 runs) | 0 each |
| `members counts` (19 members, 38 comparisons) | 0 |
| `n2 member_-1.0_R2.json`, `..._R1.json` | 0, 0 |
| 17 mutated runs (`--mutate=exp_shift, exp_factor, n0_all, log_skip, obs_drop, i0_shift, fn_noN, fn_norm, w_shift, b_A1, m_sign, m_drop`) | 1 each, as intended |
| `mutations runs` (fired sets against declared) | 0 (17 of 17 equal) |

Development before the design: `stability.py count -0.3 --res=R2` (W = 0.970080026115613, stored 0.9700800261156147, 1.8e-15), `cminus1_mode.I0_quad` (stored digits), `linear.py check --only=C1` (pass); all exit 0.
Design saved at 02:12:58 UTC as `DESIGN.md` (sha256 515f68a5…), before any run of record.

## What failed or disagrees (all in the note's amendments A1–A5)

- **N5 grid.** The declared slices h = 0.04, 0.02 gave 2.7e-9, 1.1e-6, 2.2e-5 against the bar 1e-8 (development run); the records use h = 0.02, 0.01, 0.005 with two-step Richardson, same bar.
- **Declared B1** (bounce vs `stability.Fam` A, A′ at ρ up to 60, bar 1e-13) gave 7.1e-13 and 1.1e-10: roundoff in `stability.Fam` at large ρ (cancellation of O(ρ²) terms). Replaced by B1m against mpmath. B1m itself failed in its first run of record
  (A′ relative 1.68e-13 at ρ = 60, where A′ = 1.2e-4, roundoff floor); the bar 1e-13 is kept with relative normalization for ρ ≤ 7 and absolute for all six points. Both failing results are kept (`runs/first/bounce_first.log`; INFO line in `bounce.log`).
  This is the one place a normalization changed after a failure; the coordinator should judge whether it is acceptable.
- Declared fired sets for `obs_drop`, `n0_all`, `exp_factor` corrected on reading the code, before the runs of record (A3).
- The D1 check had a bug (positive exponent symbol returned one root); fixed in development.
- The first count set (40 runs) used an earlier script version with the same `count_new`; rerun with the final script, results equal in the 38 comparisons (first set kept).
- Nothing else disagrees with #212, #223, #232, #248 or #262: c ≠ −1 counts, W at c = −1 = κ, I₀ and Y_∞ all agree with the stored values.

## Recommended follow-ups

1. Decide the physical horizon condition: Kruskal smoothness of Y (used here) or smoothness of the perturbation (#302 says the W = κ perturbation is not smooth at S). Recount with the second.
2. Argument-principle count at c = −1 in the complex W plane to replace the sign-change scan.
3. Follow W(c) through c = −1 with the new count and recover #262's slope 0.3140 (the d = 2 point exists only at c = −1).
4. The count rests on the admission rule being a statement about Y; the same rule for the other fields (δφ, δf) jointly is not stated.

## Files

`notes/black_universe/horizon_recount.{md,py}`, `horizon_recount_output.txt`, one pointer line on #249 at the end of `linear.md`'s task 5; raw folder `~/out249/raw/I249-negative-mass-sprite2/`; `~/out249/DESIGN.md` (original), `DESIGN_amended.md`.
Nothing committed or pushed.
