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

## Results (2026-12-04; logs in `logs/`)

| id | result | verdict |
|---|---|---|
| RF1 | `RR_ref_mid`, `RR_ref_small`: M0 = 0.3 to 2.2e-16, M1 constant to 6.2e-15 (mid) and 1.4e-14 (small); `sign` exit 1 | PASS, mutation fires |
| V1 | `RR_check`: mid 1.371e-5 (bar 1e-2) passes; **small 3.835e-2 fails** | FAIL (small) |
| V2 | errors do not shrink monotonically with h in either case; order over the last halving 0.57 (mid), 1.15 (small) | reported |
| V3 | `RR_check_mut_shift`: both cases fail V1 against 2 (M1 + 0.012) | mutation fires |
| K1 | Mac against laptop at h = 0.000625: mid 9.6e-10, small 1.8e-7 of 2 M1 (bar 1e-6); `hnext` 4.4e-5 and 2.0e-2, exit 1 | PASS, mutation fires |
| R1 | the last zoom level changes rmin by at most 6e-4 of the bias; the least radius sits at x+ 3.33 to 3.40 (small) and 3.42 to 3.46 (mid), before the dust ends at 3.5 | reading |

Small hole, rmin - 2 M1 over 2 M1, by h (0.000625 to 0.0000390625): +5.03, +3.01, +2.44, +8.53, +3.84 %. Every reading is high.
R1 says the zoom has converged on the march's own boundary ray, so the march sets the bias, not the zoom depth. XP and rcut do
not change it (the kit's diagnostics). The numerical boundary ray of the small case turns before the dust ends, about 0.1 to 0.17
in x+ early; in the exact spacetime the event horizon shrinks until the dust ends.
