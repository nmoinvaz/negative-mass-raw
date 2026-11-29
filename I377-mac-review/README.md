# I377-mac-review: the coordinator's review of #377 and #316 (reruns and an own check of the four weight-7 masters)

Machine: the coordinator's Mac. Issues: https://github.com/nmoinvaz/negative-mass/issues/377 and /316. Runs read: `I377-mac`
(be0cfe60), `I316-mac` (948109df).

## The check (declared before it is run)

- Reruns on main (both scripts reached main with #378's merge, d1c6151): `order8_reduce.py` nominal (#316's `run_05` settings) and
  `order8_masters.py` nominal (#377's `run_03_nominal`). Criterion: every check line equal to the output of record.
- `ind377.py` imports nothing from the repository (the same method as `I378-mac-review/ind378.py`). For ⟨lt⁴D₃⟩, ⟨lt⁴θC⟩, ⟨lt³θK₂⟩
  and ⟨lt²CK₂⟩ (lt = ln(2 cos θ), C = Cl₂(π − 2θ), D₃ = Cl₃(π − 2θ) + ¾ζ(3), K₂(θ) = ∫₀^θ lt², ⟨f⟩ = ∫₀^{π/2} f dθ) it compares
  #377's closed forms (note table) with its own nested tanh-sinh quadrature at 34 digits. Criterion IND: relative 1e-25 for all four.
- Mutation `z7_scale` (the ζ(7) coefficient × 1.001): IND fails for all four.

## Result (2026-11-29)

- `rerun_316_run05.log` (`order8_reduce.py sym show rules stageA cf rd4 reduce masters rel x1`) and `rerun_377_run03.log`
  (`order8_masters.py`): every check line equals `I316-mac/run_05_nominal.log` and `I377-mac/run_03_nominal.log` (timings aside).
- `ind377_run1.txt`: IND passes for all four masters, relative 2.05e-29, 5.97e-34, 1.34e-30, 1.15e-33. `ind377_mut_z7_scale.txt`: the
  mutation fires for all four.
