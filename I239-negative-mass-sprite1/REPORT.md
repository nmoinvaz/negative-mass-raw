# Report on #239: the c = −1.5 floor of #217

Worktree `~/w239` (main at 229b849), raw folder `~/out239/raw/I239-negative-mass-sprite1/` (README first), design copy `~/out239/DESIGN.md` (saved 22:32 UTC, before the first run of record at 22:43 UTC).
Nothing committed, pushed or posted. Status words as in AGENTS.md; every number is *numerical evidence*.

## Answer

The floor is not roundoff and not a mode of rate W. It is the **static defect of the scheme**: the one-step error D of the second-order cell on the exact member
(5.0e-3 h⁴ in r, 8.9e-3 h⁴ in f, 3.6e-3 h⁴ in φ, at the throat, l = −0.25 … −1.43). D seeds the growing mode at first order (this is A\*ₕ ∝ h², 99.6 % of it from |l| ≤ 3) and,
at second order in that seed, a part ρ(t) that the one-parameter family A cannot tune. ρ grows at 1.14 to 1.2 per unit t (asymptotically about 1.05 to 1.10), not at W = 0.494,
and crosses the departure level at T_res = 13.2, 15.3, 17.2, 19.2 for h = 0.02 … 0.0025.

1. **What #217's series floor is.** The bisection of the fate does not find the zero of the mode. At the stored A\*ₕ the diagonal Y(t) dips to −Y0 and no further (min Y = −2.000003e-05 at h = 0.01; the same at all four h, margins ≤ 1.9e-5).
   Below |A − A\*| ≈ α = A\*ₕ − A∞ = 6.2e-8, 2.2e-8, 8.5e-9, 3.2e-9 (h = 0.02 … 0.0025) nothing is left to tune, and T saturates at the two crossing times of that one path (14.96 and 16.60 at h = 0.01). The path model reproduces all 34 stored series points to 0.000.
   α ∝ e^{−W t_g} with the grazing time t_g rising 1.85 per halving, which is the "h^1.3" (α falls 2.8, 2.6, 2.6 per halving).
2. **Attribution with a mutation that moves it.** The scheme with λ D added in every cell is exactly static at λ = 1. Then A\* = 0 and the series of #217 shows **no floor** to |A − A\*| = 3.2e-12, with T(e = 11.5) = 31.6, 31.8 (standard 15.0, 16.6) at h = 0.01 and the same at h = 0.005.
   For λ = 0.25 … 2, A∞ ∝ (1 − λ) to 0.1 %, and T_res moves by +0.54, +1.29, +2.56 (λ = 0.25, 0.5, 0.75), +2.32, +1.09 (λ = 1.25, 1.5), against +0.51, +1.22, +2.43, +2.43, +1.22 from the quadratic law (largest difference 0.13; that law was written after seeing the scan).
3. **Roundoff is ruled out with margins.** Noise on every ray node at ε = 1e-15, 1e-13, 1e-11 moves ρ(15) by 3e-6, 3e-6, 9e-5 (relative; the first two are the change of the bit pattern); at 1e-9, 1e-8, 1e-7 by 0.9 %, 8.6 %, 86 %, linear in ε (slope 1.000).
   The 80-bit kernel moves it by ≤ 6.3e-6; reassociated sums move A\*ₕ by 5.8e-15 and no T by more than 0.00. One change of arithmetic is 1.5e-14 in A, the floor is 2.2e-8. Roundoff limits a double run of this family to T ≈ 38 (|A − A\*| ≈ 1.4e-13).
4. **ρ is second order.** About A∞, Y is linear in A (Q/ρ ≤ 4.8e-3). In the balanced scheme (no defect) the even part of Y in A is K₂ a² to 0.5 % over a = 3e-8 … 6.8e-7, with K₂(15) = 6.8e7 and a growth rate of 1.15 to 1.23.
   ρ(15) = 0.4 to 0.5 K₂ A∞² for h = 0.02 … 0.0025; ρ(9) is first order (h², exponents 1.98, 2.00, 2.00), ρ(15) is quadratic in 1 − λ.
5. **A finding beyond the issue:** ρ depends on the family's extraction level at fixed h (ρ(15) ∝ Y_ext^0.50 over 5e-5 … 1e-3, A∞ to 2 %), and K₂ follows the family's far-field size, which grows with the extraction time t_s that rises as h falls.
   With the family extracted at the same t_s at h = 0.005 and 0.01, K₂ is equal to 0.7 % and ρ(15) falls by h^4.4 (prediction written before the run: met).

## Acceptance criteria

| criterion | result |
|---|---|
| planted case: one stored floor reproduced with `evolve.py` unchanged | met: A\*ₕ bounds and 91 points bit for bit; `evolve.py check` 10 of 10; `check --mutate=vterm_sign` fires E1, E4, E5, E7 (declared), exit 1 |
| extended precision, or data perturbed at a declared level, moves the floor as a stated hypothesis predicts | 80-bit: no move (6e-6), as H2 predicts and H1 does not. Noise: moves it linearly from 1e-9 up (slope 1.000), none at ≤ 1e-11 |
| or: named term with a mutation that moves it | **met**: static defect D at the throat; λ-scaling and λ = 1 as above |
| every check can fail | 9 new checks, 7 mutations, each fires its declared set (exit 1); the declared sets of 3 mutations were computed in development, before the runs of record (amendment A7) |
| planted truth before real data | C4: the balanced scheme at A = ±3e-8 has A∞ = 0, estimator returns it to 1.4e-4 relative |
| declared pass rules | 15 of 19 met (below) |

## Commands and exit codes

All from `notes/black_universe`, `nice -n 10`, one thread, ≤ 4 processes, `PYTHONDONTWRITEBYTECODE=1`. The first line of each log in `runs/` and `post/` is its command; `evolve_floor_output.txt` Sec. 5 lists them.

| command | exit |
|---|---|
| `evolve.py job --c=-1.5 --h=0.01` (reproduction, `probe/`) | 0 |
| `evolve.py check` | 0 (10 of 10) |
| `evolve.py check --mutate=vterm_sign` | 1 (fires E1, E4, E5, E7) |
| `evolve_floor.py check` | 0 (9 of 9) |
| `evolve_floor.py check --mutate=` xedge, defect_sign, lam_off, yhat_scale, noise_dead, ld_as_double, reorder_big | 1 each, fired = declared |
| 61 run logs (`est` ×40, `even` ×9, `series` ×3, `depart` ×4, `noise`, `quad`, `k2t`, `defect`, `graze`) | 0, except `graze` 1 (its rule T16 is not met) |
| `evolve_floor.py post --raw=…` | 1 (four rules not met) |

## What failed or disagrees

- **T2**: the exponent rule (p within 0.15 of 1 or 2, from λ = 0.5, 1.5 at t = 12, 15) is not met: p = 1.25, 1.93, 2.13, 1.72, because ρ mixes a first-order part (t ≤ 12) and a second-order part (t ≥ 15).
- **T3d**: the ρ(15) removed by the three t-regions adds to 149 %, not 100 % (second order). The mode seed itself adds to 106 % (rule met).
- **T7**: balanced member with noise: T falls by 4.50 and 4.86 per decade (ε = 1e-11 … 1e-7; predicted 4.66), but 1.99 between 1e-13 and 1e-11, where the arithmetic's roundoff takes over (T = 37.9). The rule "every pair within 15 %" is not met.
- **T16**: the crossing of −Y0 at the stored A\* differs from the stored saturated T by 0.028, 0.042, 0.074 (h = 0.01, 0.005, 0.0025; rule 0.05). The series point sits 3e-12 from A\*.
- Not explained: the rate of ρ (asymptotically 1.05 to 1.10 against κ + W = 1.046 and 2κ = 1.103, not separated; 2W is disfavoured, 3W excluded), and the factor 0.36 to 0.58 between ρ(15) and K₂ A∞² (cross terms).
- The estimator of A∞ is uncertain to ±3.5e-9 (0.21 of the floor): ρ(15) to ±20 %, ρ(12) to ±60 %, ρ(17), ρ(19) to ≤ 3 %.
- Process: the design was written after four development probes (listed in the note, 1.1); the first T1 attempt (bisection at A\* = 0) failed and the first T2/T3 (one refinement) were superseded (A2, A3, in the note with the reasons; first logs in `runs/v1`); checks C5, C8, C9 were respecified after their first coding failed or could not fail (A5).
- `D_f` at h = 0.0025 is roundoff-limited (6e-13 at l = −6.4); no balanced run was made at that h.

## Not done

c = −0.3 and the control c = −1 (the same code runs them; only c = −1.5 was asked); h = 0.0025 in the balanced scheme; a balanced extraction of the family (it would depart at t ≈ 50); a two-parameter grid for the cross term.

## Recommended follow-ups

1. **Balanced scheme for #217's lifetime series at c = −0.3 and c = −1** (one `series` job each at h = 0.01, 0.005, about 6 min): the window reaches T ≈ 32 (roundoff floor T ≈ 38) in place of 15 to 20; at c = −1 this gives #232 more late time.
2. **Fix the family shape across h** (extract once at the finest h, or fix t_s) and refit the slopes of #217: the floor then moves as h⁴, and the family dependence found here (ρ ∝ Y_ext^0.5) is separated from the h dependence. This is #240's question from the floor's side.
3. **Rate of the second-order response**: K₂(t) to t = 30 at h = 0.0025 in the balanced scheme, at a second member (c = −1.1, where κ and W are further apart), to separate κ + W from 2κ.
4. **Cross term**: a (λ, A) grid at t = 15, 17 to account for the 0.4 to 0.5 in ρ = 0.4 to 0.5 K₂ A∞².

## Diff for review

`notes/black_universe/evolve_floor.md` (new: design as Sec. 1, amendments 1.7, results 2 to 6), `evolve_floor.py` (new), `evolve_floor_output.txt` (new), one line added at the end of recommended task 2 of `evolution.md`.
`evolve.py`, `evolve_potential.py`, `dn.py` unchanged.
