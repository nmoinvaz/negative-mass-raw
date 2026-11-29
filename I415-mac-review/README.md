# I415-mac-review: the coordinator's check of #415 and rerun of #414

Issues: https://github.com/nmoinvaz/negative-mass/issues/415 and /414. Runs read: `I415-mac` (7bdc7653), `I414-mac` (d78be111).

## The check (declared before it is run)

- `ind415.py` (imports nothing): #415's identity G(θ) = θC + P₁₂ − D₃/2 = ζ(3)/8 at four θ in (0, π/2), with S₁,₂ from its integral
  definition by mpmath quadrature at 30 digits. Criterion: |G − ζ(3)/8| ≤ 1e-20 at all four. Mutation `d3_full` (D₃ in place of D₃/2) fails.
- #414: `scripts/check_relations.py` and `scripts/check_quotes.py` rerun from `I414-mac` (the PDFs are on this Mac's disk, not in git).

## Result (2026-11-29)

- `ind415_run1.txt`: G = ζ(3)/8 to 6.4e-31 or better at θ = 0.1, 0.7, 1.2, π/2 − 0.05. `ind415_mut.txt`: the mutation fires at all four.
- `rerun_414_relations.txt` (19 checks) and `rerun_414_quotes.txt` (26 checks): every check line equals `I414-mac/logs/run_*_base.txt`.
