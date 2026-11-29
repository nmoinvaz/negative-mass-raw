# I400-mac-review: the coordinator's review of #400 and #402

Machine: the coordinator's Mac. Issues: https://github.com/nmoinvaz/negative-mass/issues/400 and /402. Runs read: `I400-mac` (320cf606).

## The check (declared before it is run)

- `rerun_analyze.txt`: `settled_mass_restart_chain2.py analyze` (wip/i400-chain-corner2 b99a9e3) from `I400-mac`.
- The blind protocol of #402, from git: `blind/prediction.json` is committed in 53ca6dd8 (02:22:40 PST) with no `series.npz`; the 24
  chain series come in 3df6df39 (02:24:49); `prediction.json` is unchanged from 53ca6dd8 to the head.
- `ind402.py` (imports nothing): at t_dep = 38, 42, 46, 50, 54 and both h, an own departure crossing from `pair.npz` and an own plateau
  (mean of M over the last 1.0 in x⁺, #41's definition) from `series.npz`; γ₁ and the speed from `member.json` (shared). READ: t_dep
  within 2e-3, r_th within 2e-6, the plateau within 1e-9 of the record. It prints M minus #267's frozen relation per member.
- Mutation `short_window` (plateau over the last 0.5): READ fails.
