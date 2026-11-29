# I382-mac-review: the coordinator's independent check of #382's ET edge

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/382. Runs read: `I382-mac` (af5f9df4).

## The check (declared before it is run)

- `ind382.py` builds G's member at B = 0.2 with `th.family` and `dn.ellis_rays` (shared with #382, as are dn's field equations).
  It evolves the square X = 30 at h = 0.01 with **dn's `numpy` kernel** (the anti-diagonal sweep), not the `numba` row sweep #382
  uses, with fcut = 1e300 as #381. It reads every + to − zero of r₊ along x⁻ by its own node differences (as `I381-mac-review`),
  counts trapped stretches by its own code (r₋ < −1e-3 after x⁺ = 2, gaps ≤ 0.5 merged, length ≥ 0.1: #381's rule, rewritten),
  and labels each point by its own rules:
  - RC: two or more stretches;
  - LTd: one stretch reaching within 0.5 of the last crossing, and the last crossing at x⁺ < X − 1;
  - ET: at most one stretch, r₋ > 0 on every crossing from the stretch's end + 0.5, and the last crossing at x⁻ ≥ X − 1 or
    x⁺ ≥ X − 1.
- Points: five of #382's stored points at B = 0.2, h = 0.01, A read from `points/B0.2_h0.01.jsonl`: A/p*ₕ = 0.990586 (ET),
  0.9905828 (ET, 1.3e-8 in A above the edge), 0.9905823 (RC, 1.6e-9 below), 0.990547 (RC), 0.99 (LTd).
- Criteria:
  - IND1: the label equals the record's at all five points;
  - IND2: each stretch's ends equal the record's within 0.03 in x⁺ (3 h), and the last crossing's x⁺ within 0.03.
- Mutation `rm_sign` (r₋ negated): IND1 fails at every point.

## Result (2026-11-29)

`ind382.log`: 10 of 10. At all five points the own label equals the record's (ET, ET, RC, RC, LTd), and every stretch's ends and the
last crossing's x⁺ equal the record's to the printed 0.01 (e.g. 1.6e-9 in A below the edge: stretches (3.65, 6.26) and
(14.59, 20.19), last x⁺ 20.19; 1.3e-8 above: one stretch (3.65, 6.25), last x⁺ 22.53, the curve reaching x⁻ = 29.80). The numpy
kernel takes 4 to 5 s per point.

`ind382_rm_sign.log`: the mutation fails 8 of 10. **IND1 fails at 3 of 5 points, not at all five as declared.** At the two RC points,
negated r₋ still gives two or more stretches, so the label stays RC and only IND2 fires there. My declared effect was wrong; the
mutation still fires at every point (IND1 or IND2).
