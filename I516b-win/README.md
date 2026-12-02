# I516b-win: where the two codes part along the last escaping ray (#516, part 2)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/516. Code: main 7c32507 or later,
worktree `C:\Users\nathan\Source\negative-mass-i516b`; `notes/wormhole_evolution/bh_phantom_endstate.py` (code 1) and
`bh_endstate_second.py` (code 2), both with `--dump`. Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator
does the analysis.

## Why

Part 1 (`I516-win`) found the small holes' least radius r_min not settled by refinement in either code, and the codes 13 % apart at their
finest h (C = 0.2: code 1 0.1235, code 2 0.1395; C = 0.3: 0.0738, 0.0837), while each run is converged in zoom depth. r_min is the least r
along the last escaping ray at the deepest zoom level, the ray that hugs the event horizon. A development run at h = 0.000625 (C = 0.2)
already puts the two codes' minima at different x+ (6.566 and 6.436), and code 2's r_+ at its grid minimum is 0.05, not near 0. This part
stores that ray, r, r_+ and f for x+ in [4.5, 9], from both codes at the same two h, so the analysis can find where they part.

## What runs

| lane | steps | laptop time |
|---|---|---|
| 0 | code 1, h = 0.000078125, C = 0.2 and 0.3; code 1, h = 0.00015625, C = 0.2 and 0.3 | about 1.5 h |
| 1 | code 2, h = 0.000078125, C = 0.2 | about 2.1 h |
| 2 | code 2, h = 0.000078125, C = 0.3 | about 2.1 h |
| 3 | code 2, h = 0.00015625, C = 0.2 and 0.3 | about 1.1 h |

All: phantom, w3 = 0.4, box x+ ≤ 14, x− ≤ 3, rcut 0.02, R = 16, 6 levels, #513's data, `--dump=4.5,9`. Cap 6 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

- D1: every run writes a dump whose least r lies inside the window (not at its ends) and equals the run's r_min within 1e-6 (the dump
  is the ray the reader uses).
- D2: the runs at h = 0.00015625 reproduce part 1's / #514's r_min for the same code and C within 1e-6 (the same computation; checks that
  `--dump` changes nothing).
- Reported, not gated (the analysis): along x+, the first point where the two codes' r on their dumped rays differ by more than 1 % at the
  same h, and the same between the two h of each code; where each ray turns (r_+ = 0) and how many grid points its turn spans.

The runner reports numbers only.

## Run history

Runner: negative-mass-win-i516-me2 (claude-me2). Code worktree `C:\Users\nathan\Source\negative-mass-i516b`, detached at main 7c32507.
Python: `C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe`. Launcher `launch\launch516b.ps1` (WMI `Win32_Process.Create` of
`conhost.exe --headless cmd.exe /c laneN.cmd`), log `launch\launch516b.log`.

Launch 2026-12-02 00:53:34 (local).

| lane | queue powershell pid | keepawake powershell pid |
|---|---|---|
| 0 | 656 | 15396 |
| 1 | 23740 | 592 |
| 2 | 10836 | 20984 |
| 3 | 9332 | 8604 |

memsample powershell pid 24780. Steps of each lane as listed by `I516_LIST=1 run_lane.ps1 -Lane N` (the kit's commands, unedited).
