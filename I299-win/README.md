# I299-win: [ST17]'s own pulse through #246's settled-mass chain at D = 5, 6 (#299)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285` (continuing), the i300 worktree
(`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer` 2d294e0; script by the coordinator). Issue:
https://github.com/nmoinvaz/negative-mass/issues/299.

## Method (coordinator, 2026-11-29, before the runs of record)

- [ST17] (arXiv:1706.02070, its Table I and (3.5)): the static Ellis wormhole (a0 = 1) plus a pulse in the *normal* field's momentum
  on Σ₊, δπ₊ = c₁ exp(−c₂(x⁺ − c₃)²), π₊ = r∂₊ψ, c₂ = 16, c₃ = 0.7, c₁ = 0.25 and 0.5; their ΔE/a0 = 0.15, 0.61 (n = 3), 0.38, 1.50
  (n = 4), and x⁻_H/a0 = 2.26, 1.66 (n = 3), 1.92, 1.46 (n = 4).
- `settled_mass_st17.py`: dψ/dx = k sx c₁ exp(−c₂(sx x − c₃)²)/r on this code's '+' ray (x⁺_ST = sx x, ψ_this = k ψ_ST), the ghost
  static as in dn, r by RK4 with both fields; #246's chain (K = 28) with level 1 W1 = 0.8 wide, not #246's 2.4: [ST17]'s horizons
  lie near x⁻ = 1 to 2, and 2.4 did not fit (Mac pilot).
- **Calibration (`calib`).** ΔE = c_D(M(x⁺_ST = 5) − M_static) on the data row, c_D = (D − 2)V_(D−2). No discrete (sx, k) in
  {1, 1/√2, √2} × {1, √2, 1/√2, 2, 1/2} reproduces all four ΔE within 5 % (the best is 34 % off at n = 4). Their ΔE grows faster
  with D than this code's for one k. So for each sx, k is fitted per n to their two ΔE (least squares in k²), and x⁻_H is the test.
  On the Mac, the fitted k are 1.52 and 1.84 (sx = 1), 1.67 and 1.90 (1/√2), 1.38 and 1.74 (√2). [ST17]'s printed A₄ is twice V₄
  (#246), so an n-dependent normalization in their (2.47) is plausible; it is not resolved here.
- `all` runs the calibration and then 36 chains: three sx, n = 3, 4, c₁ = 0.25, 0.5, h = 0.01, 0.005, 0.0025, into `runs/`.
  `analyze` prints the results. The Mac ran `all` once as a pilot, about 4 min, all at the chain's limit; its results were not read
  before this README.

## Criteria (declared now)

- Every chain ends with status `limit` (or its error is reported).
- The issue's test: at the finest h, x⁻_H × sx within 5 % of [ST17]'s for all four cases, for some sx (with its fitted k). Report
  which sx, if any.
- E = c_D M at x⁺_ST = 5, at formation (the first trapped cell) and settled (plateau over the last 1.0 of x⁺), against [ST17]'s E_f
  = 6.28, 9.87 (#246: their E_f is the static throat's value).
- Control: #246's planted Tangherlini (PT1, its four cases at n = 3, 4 and its four h) through the same chain at W1 = 0.8
  (`settled_mass_st17.py planted`), to #246's bars. Mac pilot: 4 of 4 pass, 113 s. Its mutation `no_zoom` ran in #246.

## Commands (laptop)

From PowerShell: `git -C C:\Users\nathan\Source\negative-mass-i300 pull --ff-only origin wip/i300-d5-finer`, then start
`run.ps1` and `keepawake.ps1 -QueuePid <its pid>` through WMI with `conhost.exe --headless` as #300's lanes were. `run.ps1` runs
`planted`, `all` and `analyze` in order, one process at below-normal priority, and writes `run_done` (`done` or `failed`).

## Run history

Laptop's code: the i300 worktree (`C:\Users\nathan\Source\negative-mass-i300`, `wip/i300-d5-finer-win`) at 2d294e0, `settled_mass_st17.py`
unchanged; Python 3.14.10, numba 0.68.1, numpy 2.5.4. `run.ps1` and `keepawake.ps1` are the coordinator's.

- **Launch** 2026-11-28 18:37:34 through WMI with `conhost.exe --headless` (`run.ps1`, conhost pid 4788; `keepawake.ps1`, conhost pid
  26024, `-QueuePid 4788`), beside #300's two lanes and #287's `run.ps1` (four python processes on the 4 cores at below-normal priority,
  #287's for 39 s); 18.2 GiB free at launch.
- **Steps** (`queue.log`; `run_done` holds `done`; `keep-awake end` at 18:46:35; the three `.err` files are empty):

  | step | started | ended | rc | what the log ends with |
  |---|---|---|---|---|
  | `planted` | 18:37:35 | 18:40:46 (3 min 11 s) | 0 | `4 checks, 0 failed; 190 s` (`[pass]` PT1-5S, PT1-5G, PT1-6S, PT1-6G) |
  | `all` | 18:40:46 | 18:46:27 (5 min 41 s) | 0 | calibration, then 36 chains, all `limit` |
  | `analyze` | 18:46:27 | 18:46:28 (1 s) | 0 | 36 rows, then `conventions whose x-_H is within 5 % of [ST17] for all four cases at the finest h: none` |

  Total 8 min 53 s wall. `calib.json`, `kfit.json` and `runs/` (72 files, 7.7 MB) hold the output; `logs/analyze.log` is the table the
  coordinator reads. The laptop's planted control passed 4 of 4, as the Mac pilot did (Mac 113 s, here 190 s with four processes running).
