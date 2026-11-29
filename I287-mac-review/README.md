# I287-mac-review: the coordinator's independent check of #287's map of G's prompt branch

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/287. Laptop run: `I287-win` (912c5e73).

## The check (declared before it is run)

- `ind287.py` (this folder) evolves the same data (#41's `run_real_g` builds them; only `r["data"]` is used) with **dn.evolve**, dn's own
  kernel and stepping, not #41's `evolve_box`/`row_step2`, and reads r₊ and r₋ by **centred node differences**, not #41's
  `cell_window`. It finds every + to − zero of r₊ along x⁻ in every node column, and r₋ there by linear interpolation.
- Shared with the map: the data (family G at B, p*ₕ − 1e-8, #266's p*ₕ), dn's field equations (`kernel_params`), the grid h.
- Cases: B = 0.2 and 0.165 at h = 0.01.
- Criteria:
  - IND1: the trapped stretch after x⁺ = 2 (r₋ < −1e-3 on the crossing) has both ends within 2 h + 1 % of the map's
    (`I287-win/runs/G_B<B>_h0.01/zeros.npz`, same rule);
  - IND2: r₋ on the crossing is > 0 at every crossing with x⁺ ≥ the stretch's end + 0.5, up to x⁺ = 8.
- Mutation `rm_sign` (r₋ negated): IND1 must fail.
