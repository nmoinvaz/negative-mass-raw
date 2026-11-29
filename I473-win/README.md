# I473-win: the tanh shift check's lscale mutation at sigmaR = 16 for m = 3/2 and 5/2 (#473)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/473. Code: `notes/warp/tanh_spectrum.py`
at main 884f570 or later (`--planted_ms`), worktree `C:\Users\nathan\Source\negative-mass-i473`. Kit by the coordinator (`run_lane.ps1`,
`keepawake.ps1`, `memsample.ps1` from #472's kit, one lane).

## What runs (one lane, one process at a time; size of #141's `shift_p340`: `--part=shift --sigmas=16 --p=16:340 --npan=320`)

| step | extra options |
|---|---|
| `shift_p340_m1.5_lscale` | `--planted_ms=1.5 --mutate=lscale` |
| `shift_p340_m2.5_lscale` | `--planted_ms=2.5 --mutate=lscale` |
| `shift_p340_m1.5` | `--planted_ms=1.5` (the unmutated sector) |

#141's `shift_p340` (three sectors) took 2 h 57 min and 12.94 GiB on dh610; the laptop ran #472's p = 200 in 21 min against dh610's
50 min. A mutated step exits 1 by design and the lane goes on; an unmutated step that exits non-zero stops the lane. Cap: 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- LSC: each mutated step prints `[FAIL] shift` with its sector's worst level error above 1e-9 (at σR = 8 the mutation gave 1.0e-2 and
  8.2e-3 for these m; #141).
- REP: the unmutated m = 3/2 step prints `[PASS] shift`, its `top |mu|` equals #141's (`I141-dh610/shift_p340.log`: 0.6000000000) to the
  10 printed digits, and its worst error is within a factor 10 of #141's 2.9e-15. The issue's "exactly" is read as the printed `top |mu|`:
  the worst error is roundoff and differs between machines (the Mac read 1.2e-14 against dh610's 7.1e-15 for #141's planted check).
  The coordinator reads both from the logs; the runner reports the numbers only.

## Run history

(the runner fills this in: launch time and pids, each step's start, end, rc, wall and peak memory, anything unexpected)
