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

## Run history

Laptop's code: the i300 worktree (`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer-win`) at 2d294e0, which holds
`settled_mass_prompt.py` of f86fce2, unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run.ps1` and `keepawake.ps1` are the coordinator's.

- **Launch** 2026-11-28 18:37:34 through WMI with `conhost.exe --headless` (`run.ps1`, conhost pid 14240; `keepawake.ps1`, conhost pid
  15012, `-QueuePid 14240`), beside #300's two lanes, #299's `run.ps1` and its keep-awake (four python processes on the 4 cores at
  below-normal priority); 18.2 GiB free at launch.
- **Steps**: `mapall` (pid 19464) started 18:37:35 and ended 18:38:14 (39 s), rc 0. `run_done` holds `done`. `keep-awake end` at
  18:38:35. `logs/mapall.log.err` is empty. 16.9 GiB free afterwards.
- **Output**: nine maps `runs/G_B<B>_h<h>/{map.json, zeros.npz}` with the p*ₕ bisection summary beside each; every (B, h) completed its map.
  `map.json` per (B, h), for the record (the reading is the coordinator's):

  | B | h | status | zeros | untrapped_zeros | last_trapped_xp |
  |---|---|---|---|---|---|
  | 0.165 | 0.02 | level 0: horizon lost at x+ = 5.2100, F = 0.848 | 459 | 269 | 5.81 |
  | 0.165 | 0.01 | level 0: horizon lost at x+ = 5.0150, F = 0.8445 | 883 | 549 | 5.485 |
  | 0.165 | 0.005 | level 0: horizon lost at x+ = 4.9675, F = 0.8436 | 1751 | 1122 | 5.4125 |
  | 0.175 | 0.02 | level 0: horizon lost at x+ = 4.8900, F = 0.8247 | 434 | 274 | 5.25 |
  | 0.175 | 0.01 | level 0: horizon lost at x+ = 4.7750, F = 0.8222 | 845 | 553 | 5.095 |
  | 0.175 | 0.005 | level 0: horizon lost at x+ = 4.7625, F = 0.8217 | 1691 | 1135 | 5.0725 |
  | 0.2 | 0.02 | level 0: horizon lost at x+ = 4.5900, F = 0.7722 | 414 | 279 | 4.79 |
  | 0.2 | 0.01 | level 0: horizon lost at x+ = 4.5850, F = 0.7717 | 825 | 571 | 4.775 |
  | 0.2 | 0.005 | level 0: horizon lost at x+ = 4.5825, F = 0.7715 | 1653 | 1168 | 4.7725 |

  At B = 0.2, h = 0.01 the count is 825 zeros in 825 columns, the Mac pilot's number. Every `columns_with_zeros` equals `zeros`.
