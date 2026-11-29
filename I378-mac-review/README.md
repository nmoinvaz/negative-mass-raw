# I378-mac-review: the coordinator's review of #378 (rerun and an independent check of two weight-8 masters)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/378. Runs read: `I378-mac` (a11ddafa).

## The check (declared before it is run)

- Rerun at wip/i378-weight8 4f1727a: the two quadratures (`masters_145`, `masters_150`), `num pslq table` and `exact w7 --nq=45`.
  Criteria: `table_270.json`, `stats_270.json` and both masters files byte-equal to the record; every check line equal.
- `ind378.py` imports nothing from the repository and does not use #378's iterated-integral evaluator. For ⟨lt³ C K₂⟩ and
  ⟨lt⁴ θ K₂⟩ (two of the six free weight-8 masters, both with ζ(5, 3); lt = ln(2 cos θ), C = Cl₂(π − 2θ), K₂(θ) = ∫₀^θ lt²,
  ⟨f⟩ = ∫₀^{π/2} f dθ) it computes:
  - the integral by nested tanh-sinh quadrature (mpmath, 34 digits; K₂ by its own inner quadrature);
  - the closed form π(c₁π⁸ + c₂π²ζ(3)² + c₃ζ(3)ζ(5) + c₄ζ(5, 3)) with the note's c, and ζ(5, 3) = Σₙ (ζ(3) − ζ(3, n))/n⁵ (Hurwitz
    zeta, `mp.nsum`), checked against its first 20 digits printed in the literature value 0.037707672984847544011.
  - Criterion IND: closed form and quadrature agree to 25 digits (relative 1e-25) for both masters.
- Mutation `c4_sign` (c₄ negated): IND fails for both.

## Result (2026-11-29)

- Rerun: `masters_145.json`, `masters_150.json`, `table_270.json`, `stats_270.json` byte-equal to the record (`cmp`). `rerun_num.log`
  equals `run_03_num.log` except the paths; `rerun_exact.log` has the record's 16 CHECK lines with the same numbers (timings aside;
  PL8 2.45e-37). SUMMARY all checks pass in both.
- `ind378_run1.txt`: IND passes for both masters. ⟨lt³ C K₂⟩ = −0.37395967599746376249838455616 (closed form and quadrature,
  relative 4.9e-33); ⟨lt⁴ θ K₂⟩ = 19.955295647418220910542379927 (2.5e-29). ζ(5, 3) by the Hurwitz sum = 0.03770767298484754401130.
  The quadrature carries a spurious imaginary part ≤ 3e-30 from ln(2 cos θ) at θ = π/2 in mpmath; it is below the bar.
- `ind378_mut_c4_sign.txt`: the mutation fires for both.
