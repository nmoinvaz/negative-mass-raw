# I247-win: #41's settled mass of family S at D = 4 past #41's limit, K = 28 and dxp = 18 (#247 part 1)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/settled_mass_s_long.py`
on `wip/i247-s-long` 3a5d083 (coordinator), worktree `C:\Users\nathan\Source\negative-mass-i247`. Issue:
https://github.com/nmoinvaz/negative-mass/issues/247. Part 2 of the issue (the event horizon) is not in this folder.

## Method (coordinator, 2026-11-29, before the runs)

- #41's `settled_mass.py` with `CRIT` K = 28 (e^{−f} to F1·2²⁸ = 4.0e8, as #246 at D = 5, 6) and dxp = 18 (#286's value); nothing
  else changes. p*ₕ is #41's (`I41-rpi5/runs/pstar_h<h>.json`), δ = 1e-8.
- `run.ps1`: `planted` (#41's exact Schwarzschild, K = 28, at h = 0.02, 0.01, 0.005, 0.0025), then `job` at the four h, then `analyze`.
- Mac pilot: the h = 0.02 job took 9 s (213 MB), status `limit`, 29 levels, e^{−f} to 4.0e8, x⁺ to 23.2. The planted case at h = 0.02
  took 1.7 s: max |M − 0.3| 1.26e-4, status `limit`. By h⁻² per halving, expect about 3 GB and minutes at h = 0.005, and about
  13 GB and 10 to 20 min at 0.0025.

## Criteria (declared now)

- LIM: every chain ends with status `limit`, with x⁺ − x⁺_f ≥ 15.
- PL (the issue's first line): the plateau mean over x⁺ − x⁺_f ∈ [5, 15] at K = 28 is within 1e-5 of #41's K = 20 plateau (over
  [5, end] of #41's run) at each of the four h.
- PT: the planted Schwarzschild at K = 28 reaches the limit, with max |M − 0.3| ≤ 1e-4 (#41's bar) at h = 0.0025. The errors at all
  four h are printed.
- Mutation `pl_shift` (K = 28 plateau + 2e-5): PL fails. `analyze` exits 1 when a check fails.

## Commands (laptop)

`git -C C:\Users\nathan\Source\negative-mass fetch -q origin`, then `git -C C:\Users\nathan\Source\negative-mass worktree add --detach
C:\Users\nathan\Source\negative-mass-i247 origin/wip/i247-s-long`. Start `run.ps1` and `keepawake.ps1 -QueuePid <its pid>` through WMI with
`conhost.exe --headless`, as for I299-win. `run_done` is `done` or `failed`; `analyze`'s rc is in `queue.log`. Then run
`analyze --mutate=pl_shift` once by hand into `logs\analyze_pl_shift.log`.
