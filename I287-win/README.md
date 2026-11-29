# I287-win: the r₊ = 0 curves of family G's prompt collapse above the end of the stall (#287)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), the i300 worktree
(`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer` f86fce2; script by the coordinator). Issue:
https://github.com/nmoinvaz/negative-mass/issues/287 (and the coordinator's diagnosis there).

## Method (coordinator, 2026-11-29, before the runs of record)

- `settled_mass_prompt.py mapall --raw=<this folder> --raw266=<raw>\I266-mac`, one process, about 1 to 5 min:
  - for B = 0.165, 0.175, 0.2 and h = 0.02, 0.01, 0.005, #41's level 0 on G's member at p*ₕ − 1e-8;
  - p*ₕ is #266's bisection (B = 0.2) or its stall-scan row (B = 0.165, 0.175; hi − lo ≤ 1e-12);
  - every zero of r₊ (+ to −) in every column, with r, r₋ and e^{−f} there, into `runs/G_B<B>_h<h>/zeros.npz` and `map.json`.
- Mac pilot, B = 0.2, h = 0.01: 825 crossings in 825 columns. The throat runs to x⁺ ≈ 1.6, r₋ > 0 to 3.6, trapped (r₋ < 0) for 3.6
  to 4.8, then r₋ > 0 again and growing (+0.51 at x⁺ = 8).
- Control: `settled_mass_prompt.py job --B=0.1 --h=0.01 ...` (the scaled trapped bar) reproduces #266's stored B = 0.1 chain bit for
  bit on the Mac.

## Criteria (declared now)

- Every (B, h) completes its map (or the error is reported).
- Per (B, h): the x⁺ interval where the r₊ = 0 crossing is trapped (r₋ < 0), and whether r₋ stays positive to the end of level 0
  after it. The same picture at the three h (the interval's ends within 2 % between h = 0.01 and 0.005) is what the analysis will read.
- If at some B a trapped crossing persists to the end of level 0, the issue's settled-mass task applies there (a follow-up); if none
  does, the prompt branch shows no lasting apparent horizon at δ = 1e-8, which is the result.

## Commands (laptop)

After the same pull as I299-win, start `run.ps1` and `keepawake.ps1 -QueuePid <its pid>` through WMI with `conhost.exe --headless`.
`run.ps1` runs `mapall`, one process at below-normal priority, and writes `run_done`.
