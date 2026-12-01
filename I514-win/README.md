# I514-win: the least horizon radius of the small holes a phantom pulse leaves, in both codes (#514)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/514. Code: main 0aa842c or later,
worktree `C:\Users\nathan\Source\negative-mass-i514`; the coordinator's `notes/wormhole_evolution/bh_phantom_endstate.py` (code 1) and
`bh_endstate_second.py` (code 2, the independent code of `I513-mac-review`). Thresholds p*_h from `I40-dh610` (read only). Kit by the
coordinator; the coordinator does the analysis.

## Why

#513 (`notes/wormhole_evolution/bh_phantom_endstate.md`) found that no phantom pulse with C ≤ 0.5 removes the black hole's horizon. The
least radius r_min of the small holes it leaves (C ≥ 0.19) is uncertain by up to 20 %:

| C | code 1, h = 0.000625 | 0.0003125 | 0.00015625 | code 2, h = 0.000625 | 0.0003125 (diagnostic) |
|---|---|---|---|---|---|
| 0.19 | 0.18594 | 0.16521 | | | |
| 0.2 | 0.12409 | 0.12348 | 0.12274 | 0.14914 | 0.13470 |
| 0.25 | 0.07914 | 0.08890 | | | |
| 0.3 | 0.07157 | 0.07175 | 0.07135 | 0.07519 | 0.07806 |
| 0.5 | 0.09271 | 0.09377 | 0.09661 | | |

(From I513-win and I513-mac-review.)

## What runs

| lane | steps |
|---|---|
| 0 | code 1 at h = 0.00015625 for C = 0.19, 0.2, 0.25, 0.3, 0.5; code 1 at h = 0.000078125 for C = 0.19, 0.2; code 2 at h = 0.00015625 for C = 0.3 |
| 1 | code 1 at h = 0.000078125 for C = 0.25, 0.3, 0.5; code 2 at h = 0.00015625 for C = 0.5 |
| 2 | code 2 at h = 0.0003125 for the five C; code 2 at h = 0.00015625 for C = 0.19 |
| 3 | code 2 at h = 0.00015625 for C = 0.2, 0.25 |

All runs: phantom (eps3 = −1), box x+ ≤ 14, x− ≤ 3, rcut 0.02, R = 16, 6 levels, #513's data. Code 1 writes `runs\`, code 2 `runs2\`.
Laptop times from I513-win: code 1 about 8 min at h = 0.00015625, so about 30 min at 0.000078125; code 2 about 15 min at 0.0003125 and
about 1 h at 0.00015625. Each lane should end within 3 h. Cap 6 h per step. Memory is small (both codes keep two rows).

## Criteria (declared by the coordinator before the runs, 2026-12-01)

- CONV1: code 1's r_min at h = 0.00015625 and 0.000078125 agree within 2 % for each C.
- CONV2: code 2's r_min at h = 0.0003125 and 0.00015625 agree within 2 % for each C.
- XC: at each code's finest h (code 1 0.000078125, code 2 0.00015625), the two r_min agree within 2 % for each C.
- CLS: every run reads H (a horizon remains) by #513's rule.
- Mutation: `bh_phantom_endstate.py analyze --raw=<this folder> --mutate=rmin_scale` fails CONV1.
- Reported, not gated: r_min against h for both codes; the order of convergence where three h exist (code 1: 0.0003125 from I513-win,
  0.00015625, 0.000078125); x+ at r_min and b.
- If CONV1 and CONV2 pass and XC fails, the two codes converge to different limits: that stops the use of r_min until the cause is known.
  If a CONV fails, r_min is reported with the spread over h as its error bar, and the cause is a follow-up.

The runner reports numbers only.

## Run history

(The runner fills this in.)
