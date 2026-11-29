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

## Result (2026-11-29)

`ind381.log`: 8 of 12. IND1 passes in all four runs: the same crossings as #386's, with r₋ equal to 1.1e-11 to 4.6e-11 between dn's
two kernels. IND2 passes in all four: one trapped stretch ending at x⁺ 5.22 (B = 0.175) and 4.76 (B = 0.2), then r₋ > 0 to the
curve's end. **IND3 fails in all four as worded:** the last crossing lies at x⁻ = 29.85 (B = 0.175) and 29.43 (B = 0.2), not within
2h = 0.04 of the top. My bar was wrong for this curve. It runs nearly along x⁻, so the last sampled column's crossing can sit up to
(dx⁻/dx⁺)·h below the edge: at B = 0.2 the last crossings step 27.75 → 28.30 → 28.86 → 29.43 in x⁻ per column of 0.02 in x⁺ (0.56 per column). r₋ at the
last crossing is +0.705, which passes IND3's second clause. The failure stays recorded. `ind381_rm_sign.log`: IND2 fails in all
four, as declared.
