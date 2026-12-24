# Report: #327, the V ln V term of #269's exact family at finite β

Files (worktree ~/w327, nothing committed): new `notes/black_universe/log_at_S_beta.py`, `log_at_S_beta.md`, `log_at_S_beta_output.txt`; one pointer line under task 1 in `log_at_S.md`.
Raw folder `~/out327/raw/I327-negative-mass-sprite1/` (README first, `runs/` logs, `dev/`, a copy of the script and note). Design: `~/out327/DESIGN.md`, written before the script and every run of record (it is also Sec. 1 of the note).

## Answer

The coefficient of V ln V in ρ is −β/(2κ) at β = ±0.3 and ±0.05, on 24 rays (V_b = 1 and 0.05, U from −1 to 0.5). Order by order the ray ODE has the resonance P₁′ = −β/(2κ), exactly (*checked symbolically*, N = 6).
The fits of the integrated rays agree to 1e-19 relative (*numerical evidence*; bar 1e-6). At β → 0 it is #321's linear coefficient.

The reparametrization V → V(1 + aβ ln V), to first order in a, shifts the coefficient by **aβ(C − β/(2κ))**, where C is the ray's own V-coefficient. The issue's wording ("only U-proportional terms") is exact only at first order in β
(C = −U_K there). At finite β C depends on the base ray, and a constant −aβ²/(2κ) appears, so "U-proportional" depends on where U = 0 is put. This differs from the issue's statement and is reported, not smoothed over.

K → 1.01κ removes the log from the series (order 1 becomes −β/(2κδ)V^{1+δ}). Over V = 1e-5 … 1e-16 the fit still sees a slope of 0.739 of −β/(2κ), the window average of V^0.01. The planted closed form gives 0.7388.

6 of 7 mutation fire sets equal the declared ones. `narrow` fired a subset (N2, N3 and not N1, T1), and `window` was badly designed, crashed in its N job and fired nothing (Sec. "What failed").

## Acceptance

| criterion | result |
|---|---|
| V ln V coefficient of ρ against −β/(2κ) to 1e-6, β = ±0.3, ±0.05 | S1 exact; N1 max relative error 1.3e-19 (24 rays); N2 (series against rays) 1.1e-19; passes |
| reparametrization shifts only U-proportional terms | the shift is aβ(C − β/(2κ)) (S2 exact; N3 ≤ 4e-15; regression slope β, intercept −β²/(2κ) to 1e-19); U-proportional at first order in β (T1 iii, 6.5e-6 = O(β)); **not** at finite β in the literal sense |
| mutation K → 1.01κ removes the log | S3 exact; `K101` fires F1, N1 (0.261), N2, N3, T1 as declared |
| β → 0 reduces to #321 through the same code | S0(b) (series = #321's `build_background` for n ≤ 6), S4 exact, T1 (ii) −3e-22, #321's B2 reading reproduced (1.000001748) |
| each check has a mutation with a declared fire set | 6 of 7 equal; `narrow` and `window` differ |
| planted truth first | S0 (c), (d), P1–P3: closed forms against the ray 2.8e-30; P3 shows the estimator separates V^1.01 from V ln V (0.7388) |

## Commands and exit codes

Python `~/venv/bin/python`, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, from `notes/black_universe/`, at most 4 processes.

| command | exit |
|---|---|
| `log_at_S_beta.py series` | 0 (5 of 5; 6 s) |
| `log_at_S_beta.py check N --beta=0.3 / -0.3 / 0.05 / -0.05` | 0, 0, 0, 0 (3 of 3 each; 165 s) |
| `log_at_S_beta.py check M` | 0 (5 of 5; 170 s) |
| `series --mutate=K101s`, `--mutate=a2s` | 1, 1 |
| `check N --beta=0.3 --mutate=K101 / beta_sign / fit_bias / reparam_sign / narrow` | 1, 1, 1, 1, 1 |
| `check M --mutate=K101 / beta_sign / fit_bias / reparam_sign / narrow` | 1, 1, 1, 1, **0** (narrow: nothing fired in M) |
| superseded: `check N --beta=0.3 --mutate=window` / `check M --mutate=window` | 1 (crash, ValueError) / 0 |
| `log_at_S_beta.py mutations RAW/runs mut_` | 0 |

The unmutated jobs were run twice, once before and once after replacing `window` by `narrow`; the check lines are identical (`final_*` are the logs in the output file).

## What failed or disagrees

1. **Issue wording on the reparametrization.** Shift = aβ(C − β/(2κ)), not aβC (see Answer). The U-independent part −β/(2κ) is the same on every ray, and the shift depends on U only through C. The O(β²) constant is real (N3 intercept matches −β²/(2κ) to 1e-19).
2. **`window` mutation** (fit window up to V = 0.1, declared N1, N2, N3, T1): its N job crashed (a ray from V_b = 0.05 cannot be evaluated at V > V_b), its M job fired nothing (the fit stays accurate to 5e-10). Design error in the mutation, not in a check.
3. **`narrow` mutation** (V = 1e-2 … 1e-5, same declared set): fired N2 and N3 only. N1's errors are ~1e-7 and T1's are below their bars, so the 1e-6 bar does not detect a narrow window; it detects a wrong basis (`fit_bias`: N1 2.5e-5) and wrong physics. Nothing was retuned and no bar was loosened. The declared set stays on record against the observed one.
4. **The design's guess C(0) ≈ (β/2κ) ln V_b** is only the leading order; at V_b = 1 the measured C(0) is ≈ 0.57–0.59 β² (not 0).
5. **#321's `rate` mutation** normalizes by the amplitude c₂, which itself falls as V^0.01 under the mutation (0.4256), so its B2 ratio is 0.9985 and nearly 1. Here the absolute coefficient is compared, which gives 0.739.
6. Blind spots kept in the note: P1, P3, S0 (c), (d) are fired by no mutation; the series and the fit share the ODE (N2 ties them), and the independent parts are #321's integrator and `check_B1`.

## Not shown

Smoothness or non-smoothness of the nonlinear solution at S. Only first-order-in-a reparametrizations of V were tested (finite a is not a power series in V and ln V). Other members and L ≠ 1; V outside 1e-16 … 1e-5; the decaying (ln U) partner; orders past N = 6.

## Recommended follow-ups

1. A finite-a reparametrization class: find whether any function V → W(V; β) removes the V ln V term on every ray. By S2 the first-order shift is aβ(C − β/(2κ)), with C varying across rays, so a ray-independent W cannot, but this was not shown at finite a.
2. The same coefficient at c ≠ −1 (ρ_h ≠ 0, #301), where K = −2c/π and the horizon is not at the throat; whether the resonance is still at K = A′(ρ_h)/2 (not checked here).
3. The ln U partner on H⁺ (rays approaching U → 0 at fixed V).
4. Replace `narrow` by a mutation the bar can see (for example a window plus a dropped V² column), or state the window insensitivity in the note's blind spots (done there in Sec. 4).
5. Coordinator: review `log_at_S_beta_output.txt` against `runs/final_*` and the pointer line in `log_at_S.md`.
