# I381-mac-review: the coordinator's independent check of #381 (and #386) on G's prompt branch

Machine: the coordinator's Mac. Issues: https://github.com/nmoinvaz/negative-mass/issues/381 and /386. Runs read: `I381-mac`
(c2a226c4), `I386-win` (215914ea).

## The check (declared before it is run)

- `ind381.py` builds G's member at B (p*ₕ ∓ 1e-8, #266's p*ₕ at h = 0.02 from `I287-win`) with `th.family` and `dn.ellis_rays`. That
  is shared with #381, as is dn's field equations. It evolves the square X = 30 at h = 0.02 with **dn's `numpy` kernel** (the
  anti-diagonal sweep, the reference implementation), not the `numba` row sweep that #381 and #386 use, with fcut = 1e300 as #381.
  It reads every + to − zero of r₊ along x⁻ by its own node differences (the formula of `I287-mac-review/ind287.py`).
- Cases: B = 0.175 and 0.2, sides m and p (four runs).
- Criteria:
  - IND1: the crossings sit at the same column positions as #386's X = 30, h = 0.02 runs, with r₋ equal to 1e-9;
  - IND2: one trapped stretch after x⁺ = 2 (r₋ < −1e-3, gaps ≤ 0.5 merged), and r₋ > 0 on every crossing from its end + 0.5 to
    the curve's last crossing;
  - IND3: the curve's last crossing lies within 2 h of the grid's top edge (x⁻ ≥ 30 − 2h), with r₋ there > +0.5.
- Mutation `rm_sign` (r₋ negated): IND2 fails.
