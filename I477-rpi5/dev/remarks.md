Remarks on the declared sets.

- Every one of the 14 checks is in at least one declared set, so every check can fail. Ten checks are also the sole
  target of at least one control (`planted_eta`: `plant-pass`, `plant-fail`; `jets_typed`: `own-slope`, `typed-a2`;
  `link376`: `link-a`; `planted_order`: `plant-idx`; `order_sym`: `typed-lead`; `order_points`: `pts-full`;
  `order_law`: `tails-first`, `law-shift`; `bookkeeping`: `bk-offset`; `direct_indep`: `dir-delta0`, `dir-tails-true`;
  `vs349`: `bound349`, `quote349`).
- Four checks are never alone in a declared set: `ricci_guard`, `conical_guard`, `homog_guard`, `planted_bessel_guard`.
  They are #376's and #347's own checks, delegated unchanged; the mutations that reach them are the three that act inside
  #347's Ricci tensor, chain-rule jets and Frobenius step (`ric-gamma`, `jets-urr`, `frob-rho`). No mutation was written
  that fires only one of them. `ricci_guard` and `planted_bessel_guard` fire only under `ric-gamma`.
- Controls that fail by exception: with `ric-gamma` the Ricci tensor is wrong, so the symbolic recursion's linearity
  assertion ("order 0 of N is not linear in a_2") raises, and the checks that need it fail by `EXCEPTION`, not by a
  false comparison. A failure by exception is a failure; the declared set contains those checks.
- `tails-off` and `tails-first` are the controls of the method: with the tails true (or only the first free) the
  measured "order" drops and the tail-set law changes.
- `min-lenient` (valuation compared, element not) fails `planted_order`, `order_sym` and `order_points` and not
  `order_law`: the law is a per-coefficient statement and does not use the order search.
