# I386-win: #381's prompt-branch reader on squares X = 60 and 100 (#386)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing). Code: `notes/wormhole_evolution/settled_mass_prompt_wide.py`
on `wip/i386-prompt-wide` 1290dba (coordinator; it carries #381's `settled_mass_prompt_late.py` unchanged, not yet reviewed), worktree
`C:\Users\nathan\Source\negative-mass-i386`. Issue: https://github.com/nmoinvaz/negative-mass/issues/386.

## Method (coordinator, 2026-11-29, before the runs of record)

- `runs`: for B = 0.175, 0.2, sides m, p (p*ₕ ∓ 1e-8, #266's p*ₕ at h = 0.02 from `I287-win`) and X = 30, 60, 100 at h = 0.02,
  #381's `run_cmd`. Then the planted Schwarzschild (`planted_cmd schw`) at X = 100. One process.
- `analyze`: reads the stored runs only.
- Mac pilot, the hardest case (B = 0.2, m, X = 100): 40 s, about 1 GB. Class ET with one stretch (3.68, 4.76); the curve ends at the top
  edge at x⁺ = 11.36 with r₋ = +0.707; no dead cell. This is the one record-like result seen before this README.

## Criteria (declared now)

- RUN: every member run finishes with no dead cell.
- OV: on the common square (x⁺, x⁻ ≤ 29), the X = 60 and 100 crossings sit at the same positions as X = 30's, with r₋ equal to 1e-12.
- PL: the planted Schwarzschild at X = 100 is LT.
- Reported: the class per run, the stretches, where and how the r₊ = 0 curve ends, and r₋ there.
- Mutation `ov_shift` (X = 60's r₋ on the common square + 1e-9): OV fails. Run once by hand after the record.
