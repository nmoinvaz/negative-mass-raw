# I522-mac-review: the coordinator's review of #522 (planted shrinking horizon through code 1)

Machine: the coordinator's Mac (macOS, arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/522. Data under review:
`I522-win` (data commit 2a858403, head 54015c1d). Code: main 597a1f0, `notes/wormhole_evolution/bh_vaidya_planted.py` (fe62c6b),
code 1 `bh_phantom_endstate.py` unchanged. Python `~/Source/negative-mass/.venv/bin/python`, run from `notes/wormhole_evolution`.

## Criteria (declared 2026-12-04 before the runs below; the kit's own checks are in its docstring)

- RR: the kit's declared commands, run as written: `check --raw=<I522-win>`, `check ... --mutate=shift`, `ref --case=mid`,
  `ref --case=small`, `ref --case=small --mutate=sign`. Logs `logs/RR_*`. (They were run before this README was written; this
  folder records them, it does not judge them post hoc.)
- K1 (cross-machine, same code): `run --case=mid --h=0.000625` and `run --case=small --h=0.000625` on the Mac, compared with
  the laptop's `runs/v_{mid,small}_h0.000625.json`. Pass: |rmin_Mac - rmin_win| / 2 M1 <= 1e-6 in both cases. Mutation `hnext`:
  the comparison against the laptop's h = 0.0003125 JSON must fail in both cases.
- R1 (reading of the stored JSONs, no bar): for each case and h, the change of rmin over the last zoom level
  (`rmin_seq[-1] - rmin_seq[-2]`) against the bias rmin - 2 M1, and where the least radius sits (`xpmin_seq[-1]`) against the
  dust's end at x+ = 3.5. Says whether the zoom depth or the march sets the bias.

What K1 shares with the laptop's runs: all of the code and its inputs; only the machine and the numba build differ. Nothing here is
independent of code 1; the planted value 2 M1 itself rests on the script's `reference` (RF1).
