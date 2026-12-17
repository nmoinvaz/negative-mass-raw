# I586-negative-mass-sprite2: independent review of #364's parity induction (ℓ ≥ 1 test fields)

Machine: negative-mass-sprite2 (Fly sprite). Issue: https://github.com/nmoinvaz/negative-mass/issues/586
Reviews `notes/wormhole_next/parity_ell364.md` (#364), steps 1 to 3. Code: `notes/wormhole_next/review_parity364.py`
(written without reading or running `parity_ell364.py` or `parity_test_field.py`).

## Criteria, declared before any run

Every check can fail; each has a `--mutate=` that is run once and must exit 1. The main run exits 0.

- R0 (flat limit): E3, E4 with c = 1, B = 0, the ℓ term and the constraint, applied to a flat-space solution
  ψ = (T−t)^(−μ) q(r/(T−t)), are proportional to the flat wave equation with L = ℓ(ℓ+n−1). Mutation: wrong sign of L.
- R1 (identity): s² − s − ℓ(ℓ−1) = (s − ℓ)(s + ℓ − 1) on x^m, symbolic ℓ, m. Mutation: ℓ(ℓ+1) in place of ℓ(ℓ−1).
- R2 (derivation): the sum and difference of E3, E4 equal (A) and (B), with Λ = ℓ + εℓ(ℓ−1). Mutation: wrong sign of the ℓ term.
- R3 (series, ℓ = 1, 2, N = 2, generic background in the class c_i in E, B_i in x²E, B0 = B1 = 0, c from E1 with free
  constants): Q_k, S_k in x^ℓE, D_k in x^(ℓ+1)E; no resonant term in any source; each source piece has the claimed
  support; the raw E1, E3, E4 residuals vanish through ε^N. Mutations: coefL, signL, dropS, dropN, noB1.
- R4 (constraint): Φ = cD/x − TQ − S is x-independent (identity x·x∂xΦ = A_res + D·E1_res symbolic; and series) and
  vanishes when K_k = 0; with a free xK_k its x⁰ coefficient is K_k (ℓ = 1, 2, 3). Mutation: sign of T in Φ.
- R5 (control): the free-K run breaks the structure at order 1: a source x²(1+T₀)K₀ in the Q equation, wrong parity or
  below x^ℓ at ℓ = 1, 3, resonance at ℓ = 2. It must exit 1.
- R6 (added during development, before the runs of record): the raw E3, E4, constraint and S = xQ_x solved by
  undetermined coefficients with every power allowed, T = μ, equal to the recursion's series and in the claimed classes
  at ℓ = 1, 2, 3 (N = 2), ℓ = 1, 2 (N = 3). Mutations: coefL, signL (fire by the comparison with the unmutated recursion).

Resource limit: at most 4 processes, nice 10, each run under 20 minutes.

## Files

- `run_all.sh`: every run of record, with exit codes. `review_parity364_output.txt`: its output (4.5 min, one process, nice 10).
- The script and note are `notes/wormhole_next/review_parity364.py` and `.md` in the repository checkout.
