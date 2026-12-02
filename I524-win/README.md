# I524-win: an energy scan at pulse width 0.0125 (#524)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/524. Code: main 7cf8805 or later,
`notes/wormhole_evolution/bh_phantom_endstate.py` (code 1, unchanged since #519), worktree `C:\Users\nathan\Source\negative-mass-i524`.
Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis.

## Why

No phantom pulse tested removes the hole's horizon (#513 to #523). At widths 0.2, 0.1 and 0.025 the surviving horizon's least radius is
smallest at E = −1.2 (about twice the hole's mass) of the three energies tried, and larger for the stronger pulse. At width 0.0125 only
E = −1.2 was run: floor 0.00293 at h = 0.000078125 (#519), 0.00300 at half that h (#523). This scan runs four more energies there, up to
E = −9.6 (16 times the hole's mass).

## What runs

All at w3 = 0.0125, h = 0.000078125, box x+ ≤ 14, x− ≤ 3, R = 16, 6 levels, #513's data. C from `energy` (−4.6831 at C = 0.1):
E = −0.6, −2.4, −4.8, −9.6 at C = 0.0358, 0.0716, 0.1012, 0.1432; each at rcut 0.02, 0.00125 and 0.000625; and C = 0.

| lane | steps |
|---|---|
| 0 | `planted`; C = 0; E = −0.6 at rcut 0.02 and 0.00125 |
| 1 | E = −0.6 at rcut 0.000625; E = −2.4 at rcut 0.02 and 0.00125 |
| 2 | E = −2.4 at rcut 0.000625; E = −4.8 at rcut 0.02 and 0.00125 |
| 3 | E = −4.8 at rcut 0.000625; E = −9.6 at rcut 0.02, 0.00125 and 0.000625 |

About 34 min per run (I519-win); about 2.3 h per lane. Cap 3 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

Analysis:

    python3 bh_phantom_endstate.py analyze515 --raw=<this folder> --width=0.0125 --cuts=0.02,0.00125,0.000625 --targets=-0.6,-2.4,-4.8,-9.6

- PL: `planted` exits 0. CTL, ENERGY (each E within 10 % of its target) and RULE pass. (NRM and CONV do not apply: no normal control,
  one h; reported, not gated.)
- Each pulse's final class is S (a small horizon) or E (no horizon at that energy); U is reported as undecided.
- PRED-MIN: the floor at E = −1.2 (#519's 0.00293, same w3 and h) is smaller than each of the four floors here. A class E at any energy
  means the horizon is gone there, and PRED-MIN is then read on the S floors only.
- Reported: the floors against E, and whether any energy reads E.

The runner reports numbers only.

## Run history

### Launch

Launched 2026-12-02 07:59:44 (local time) on surface-laptop-4 by `launch\launch524.ps1` (log `launch\launch524.log`): WMI `Win32_Process.Create` of
`conhost.exe --headless cmd.exe /c <file>`, one `.cmd` per lane, keepawake and sampler. Code worktree `C:\Users\nathan\Source\negative-mass-i524`,
detached at main 7cf8805. Python `negative-mass-venv314`, one thread per process, below-normal priority. Runner session claude-me2.

| lane | steps | lane powershell pid | keepawake powershell pid |
|---|---|---|---|
| 0 | 4 | 18668 | 2556 |
| 1 | 3 | 22648 | 23404 |
| 2 | 3 | 11052 | 19820 |
| 3 | 4 | 25260 | 24476 |

memsample.ps1 powershell pid 22672.
