# I516-win: one more h for the small holes' least radius, in both codes (#516, part 1)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/516. Code: main 244f5fb or later,
worktree `C:\Users\nathan\Source\negative-mass-i516`; the coordinator's `notes/wormhole_evolution/bh_phantom_endstate.py` (code 1) and
`bh_endstate_second.py` (code 2). Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_endstate_second.py converge --raw=$RAW` reads this folder beside I513/I514 once it is added to its sources).

## Why

#514 found the least horizon radius r_min of the small holes not converged, and the two codes apart (`bh_endstate_converge_output.txt`):

| C (w3 = 0.4) | code 1, h = 0.000625 / 0.0003125 / 0.00015625 / 0.000078125 | code 2, h = 0.000625 / 0.0003125 / 0.00015625 |
|---|---|---|
| 0.2 | 0.12409 / 0.12348 / 0.12274 / 0.12167 | 0.14914 / 0.13469 / 0.13954 |
| 0.3 | 0.07157 / 0.07175 / 0.07135 / 0.07125 | 0.07519 / 0.07806 / 0.07847 |

Both converge in zoom depth at fixed h. This part adds one h to each code at the two C, to see whether each converges and whether they
approach each other.

## What runs

| lane | step | laptop time |
|---|---|---|
| 0 | code 1, C = 0.2, h = 0.0000390625 | about 2.3 h (4 x #514's 34 min) |
| 1 | code 1, C = 0.3, h = 0.0000390625 | about 2.3 h |
| 2 | code 2, C = 0.2, h = 0.000078125 | about 1.6 h |
| 3 | code 2, C = 0.3, h = 0.000078125 | about 1.6 h |

All: phantom (eps3 = −1), w3 = 0.4, box x+ ≤ 14, x− ≤ 3, rcut 0.02, R = 16, 6 levels, #513's data. Cap 6 h per step. Memory is small.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

- CONV1: code 1's r_min at h = 0.0000390625 is within 1 % of its value at 0.000078125, at both C.
- CONV2: code 2's r_min at h = 0.000078125 is within 2 % of its value at 0.00015625, at both C.
- XC: the two codes' r_min at their finest h agree within 5 %, at both C.
- CLS: every run reads H.
- Reported, not gated: each code's sequence over h and the differences between successive h (their ratio is the observed order).
- Reading: if CONV1 and CONV2 pass and XC fails, the codes converge to different limits, and r_min is not used until the cause is known.
  If CONV1 fails, code 1's drift (#514: steps −0.0006, −0.0007, −0.0011 at C = 0.2) is not shrinking, which points at the solution near
  the horizon (the x+ resolution there), the hypothesis #516 names.

The runner reports numbers only.

## Run history

Runner: negative-mass-win-i516-me2 (claude-me2), surface-laptop-4, Windows 11, 4 cores. Code worktree
`C:\Users\nathan\Source\negative-mass-i516`, detached at main 244f5fb. Python: `negative-mass-venv314` (set by the kit).

### Launch

Launched 2026-12-01 22:23:25 (local time) by `launch\launch516.ps1` (copy of #519's launcher with the folder renamed), through WMI
`Win32_Process.Create` of `conhost.exe --headless cmd.exe /c laneN.cmd`; one keepawake per lane and one memsample, same way.
Pids are in `launch\launch516.log`:

| piece | conhost | cmd | powershell | python (step) |
|---|---|---|---|---|
| lane 0 (code 1, C = 0.2) | 10308 | 25308 | 9388 | 22064 (child 3816) |
| lane 1 (code 1, C = 0.3) | 21392 | 23192 | 17884 | 20020 (child 3280) |
| lane 2 (code 2, C = 0.2) | 16528 | 17104 | 24832 | 10228 (child 9228) |
| lane 3 (code 2, C = 0.3) | 14024 | 1348 | 15496 | 25292 (child 23260) |
| keepawake 0, 1, 2, 3 | 25372, 4824, 23780, 15056 | | 7060, 26248, 15880, 23428 | |
| memsample | 19164 | | 11276 | |

(The step table, last log lines and peak memory follow when the lanes end.)
