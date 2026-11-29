# I395-mac-review: the coordinator's independent check of #395

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/395. Runs read: `I395-mac` (6c5c2b37).

## The check (declared before it is run)

- `table`, `report` and `analyze` of `settled_mass_prompt_edge.py` (wip/i395-edge-scan fb9d89b) rerun on the Mac from `I395-mac`
  against the output of record.
- `ind395.py` is `I382-mac-review/ind382.py` with other points: dn's **numpy** kernel, the own crossing reader, stretch counter
  and labels (rules in `I382-mac-review/README.md`), X = 30, h = 0.01. Eight of #395's stored points:
  - B = 0.155 (edge at p*ₕ): A/p*ₕ = 1 + 2.6e-7 (ET), 1 − 2.6e-7 (RC, the ref point p*ₕ − 1e-8), 0.99999 (RC), 0.9997 (LTd);
  - B = 0.1625 (edge 1.86e-3 below p*ₕ): 1 − 2.3e-7 (ET: the collapse side of p*ₕ expands), 0.9985 (ET), 0.99813867 (RC),
    0.997 (LTd).
- Criteria IND1 (label equal) and IND2 (stretch ends and last x⁺ within 0.03) as in I382-mac-review, at all eight.
- Mutation `rm_sign`: fires at every point (IND1 or IND2), as measured in I382-mac-review.
