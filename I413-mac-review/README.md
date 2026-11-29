# I413-mac-review: the coordinator's rerun of #413 and a quadrature of two masters

Issue: https://github.com/nmoinvaz/negative-mass/issues/413. Branch wip/i413-review-378 77178b0; raw `I413-mac` (ddab006d).

Declared before the runs (2026-11-29 ~13:50 UTC):

- RR413: `omega7_weight8_review.py` (default parts) and `--part=cmp` on the Mac reproduce the output of record's PASS/FAIL lines and
  printed closed forms as a set, 0 FAIL.
- IND413 (my own script `ind413.py`, mpmath only, no import of #378, #379 or #413 code): ⟨lt⁵θC⟩ and ⟨lt³θ³C⟩ (lt = ln(2 cos θ),
  C = Cl₂(π − 2θ), ⟨f⟩ = ∫₀^{π/2} f dθ) by tanh-sinh quadrature at 45 digits split at π/3, against π(c₁π⁸ + c₂π²ζ(3)² + c₃ζ(3)ζ(5) +
  c₄ζ(5,3)) with #413's printed rationals; ζ(5,3) = Σ_{m>n≥1} m⁻⁵n⁻³ = ζ(3)ζ(5) − Σ_m ζ(3, m)/m⁵ (Hurwitz), by `mp.nsum`. Agreement
  ≥ 30 digits for each. Mutation `c4_off` (c₄ + 1/1000) must fail both.

## Results

| check | result |
|---|---|
| RR413 | met: default parts 68 checks and `--part=cmp` 19 checks (87 together), 0 FAIL, the same PASS/FAIL lines and closed forms as the record as a set (`rr413_default.log`, `rr413_cmp.log`; 97 s) |
| IND413 | met: ⟨lt⁵θC⟩ 44.6 digits, ⟨lt³θ³C⟩ 46.0 digits (`ind413.log`); ζ(5,3) = 0.03770767298484754401130478229; `c4_off` fails both (`ind413_c4_off.log`) |

IND413 shares mpmath and the definitions with #413's own quadrature; it shares no code with #378, #379 or #413.
