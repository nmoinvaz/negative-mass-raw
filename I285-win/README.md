# I285-win: the roundoff scatter of family G's departure, member and plateau at δ = 1e-11, 1e-12 (D = 4, B = 0.1)

Machine: surface-laptop-4 (Windows), runner `negative-mass-win-i285`, worktree `C:\Users\nathan\Source\negative-mass-i285` on
`wip/i285-roundoff-scatter` (scripts by the coordinator, commit 57652e8), three lanes at below-normal priority, one thread each.
Issue: https://github.com/nmoinvaz/negative-mass/issues/285.

## Method (written by the coordinator 2026-11-28, before the runs of record)

- `notes/wormhole_evolution/settled_mass_rn.py --noise=U --seed=S` wraps `dn.ellis_rays` so that every run's data gets #253's
  `add_noise` (relative noise U × 2⁻⁵², uniform, every node but the corner; seed S·1000 + k for the k-th data of the process), then runs
  #267's `settled_mass_member.py` unchanged: `job` (#41's chain at p*ₕ − δ, the series of M_AH) and `member` (the pair p*ₕ ∓ δ, the
  locus and the member along the stall), with p*ₕ from #267's stored bisections (`--pstar=…\I267-mac\runs`).
- `jobs.txt`: 36 groups "U S H E", for δ = 10^−E, E = 11, 12, and h = 0.005, 0.01: the noise-free run (U = 0, S = 0) and eight
  realizations U = 64, S = 1 … 8 (the issue asks for three; eight give a usable standard deviation). Layout
  `runs/n<U>_s<S>/G_B0.1/h<H>/e<E>/{chain, member, logs}`. `settled_mass_rn_jobs.py` runs the lanes; a restarted lane skips what ended
  with rc 0.
- Pilot on the coordinator's Mac (h = 0.01, E = 12): the noise-free member's `locus.npz` and the chain's `series.npz` equal #267's
  stored files bit for bit; a noisy member (U = 64, S = 1) differs, with two data (both sides) noised; the lane runner reproduces the
  direct run bit for bit. Member 20 s, chain 5 s at h = 0.01 on the Mac. Not part of the record.

## What the analysis will read (declared now; the coordinator writes and runs it)

- Per (δ, h): the departure time t_dep at ε = 1e-3 (#267's definition), r_th and γ₁ there, and the plateau of M_AH (the mean over
  the last 1.0 of x⁺), each over the eight noisy realizations: mean and sample standard deviation.
- Gating: the noise-free realization reproduces #267's stored member and chain bit for bit at every (δ, h).
- The issue's question: whether #267's h-difference of t_dep at δ = 1e-12 (21.664 against 21.613) lies within 2 standard deviations
  of the realization scatter. Either answer is a result.

## Launch (Windows)

As I304-win: from PowerShell, detached through WMI,

    $q = Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{CommandLine="conhost.exe --headless powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\nathan\Source\negative-mass-raw\I285-win\run_lanes.ps1"}
    Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{CommandLine="conhost.exe --headless powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\nathan\Source\negative-mass-raw\I285-win\keepawake.ps1 -QueuePid $($q.ProcessId)"}

Progress: `queue.log`, `logs\lane<L>.log`; the end: `lanes_done`. choptuik-large-d's run shares the laptop; never touch its processes.

## Run history (runner negative-mass-win-i285, 2026-11-28)

- **First launch, 12:48:18** (queue pid 21948, three lanes, `logs\lane<L>.log`). Every `job` stage failed at once with rc 1 and no
  output: `settled_mass_member.py` line 62 does `import resource`, which is POSIX only (`job.log`, `job.err`, `job.rc` of each
  group, kept). The `member` stages ran normally, 36 of 36 rc 0, 49 to 99 s each. **The `member` stages in the record are from this
  launch** (code 57652e8). Its `lanes_done` (13:02:58) is kept as `lanes_done.1`.
- **Fix:** the coordinator's `resource` stub for Windows in `settled_mass_rn.py`, wip/i285-roundoff-scatter at 163c2e5 (the worktree
  was fast-forwarded to it). No other script changed.
- **Second launch, 13:04:12** (queue pid 23820, `logs\lane<L>.2.log`). The lanes skipped the `member` stages that ended rc 0 and
  reran the `job` stages, written as `job.2.log`, `job.2.err`, `job.2.rc` in each group's `logs`. **`chain` is from this launch**
  (code 163c2e5).
- `queue.log` lacks the first launch's two end lines ("all 3 lanes ended", "keep-awake end"): a `tail -F` of the runner's own
  monitor held the file against writers. The end of the first launch is `lanes_done.1` and the lane logs. The tail was stopped
  before the second launch.
- **Ends.** First launch: 14.7 min of wall time per lane (`lanes_done.1`, 13:02:58). Second launch: `all 3 lanes ended` 13:09:34
  (5.4 min, `lanes_done`), `keep-awake end` 13:09:42. 12 stages per lane, 319 to 321 s of stage time each.
- **Closing check** (`check_runs.py`, output `check_runs.txt`, exit status 2): 36 of 36 groups have `chain/series.npz`,
  `chain/summary.json`, `member/member.json` and `member/locus.npz`; the last rc of all 72 stages is 0; every pair collapses on
  the - side and expands on the + side. Mutated once each: a missing `series.npz` and a job rc of 1 fire the first bit of the
  status (exit 3 on this folder, whose gate also fails); on a scratch folder holding #267's own files as the noise-free groups the
  gate passes (4 of 4, exit 0), and one array moved by one ulp makes it fail (0 of 4, exit 2).
- **The declared gate fails on this laptop.** None of the four noise-free groups reproduces #267's stored `chain/series.npz`,
  `member/locus.npz` and `member.json` bit for bit (the Mac pilot did, at h = 0.01, E = 12). The series and locus arrays differ in
  length by a few rows, so the adaptive grid history differs. `t_dep` at ε = 1e-3, this laptop against #267:

  | h | E | this laptop | #267 | difference |
  |---|---|---|---|---|
  | 0.005 | 11 | 19.6279347 | 19.6284941 | -5.6e-4 |
  | 0.01 | 11 | 19.627491 | 19.6298565 | -2.4e-3 |
  | 0.005 | 12 | 21.6149209 | 21.6130111 | +1.9e-3 |
  | 0.01 | 12 | 21.6426186 | 21.6636574 | -2.1e-2 |

  The h-difference at E = 12 is 0.0277 here and 0.0506 in #267. Reported, not analyzed; the noisy groups' scatter is the
  coordinator's.

## Probe: where the Windows and Mac runs part (2026-11-28, the coordinator's request after the gate failed)

Code `settled_mass_rn_probe.py` at c6ac2d0 (the worktree fast-forwarded to it), run from `notes\wormhole_evolution` in a
below-normal PowerShell session with `NUMBA_NUM_THREADS=1`. The Mac's probe is `I285-mac/probe_mac`.

- `run --out=I285-win\probe_win --pstar=I267-mac\runs --h=0.01 --e=12 *> probe_win.log`: exit 0, 4 s.
- `compare I285-mac\probe_mac I285-win\probe_win *> probe_compare.txt`: exit 1, 28 items differ (P0, the versions, not counted).
- The same `run` into `probe_win2` (`probe_win2.log`): exit 0, 4 s. `compare probe_win probe_win2 *> probe_compare_self.txt`: exit 0,
  0 items differ. `probe_win2/probe_arrays.npz` (45 MiB, bit-identical to `probe_win`'s) is not committed; `probe_win2/probe.json`
  is.
- Redirected with `*>` in Windows PowerShell 5.1, the three text files are UTF-8 with a BOM.

What differs, in `probe_compare.txt`:

- P1 (numpy ufuncs on 1e5 fixed doubles): 12 of 13 entries differ (`dot` is the same), including `sqrt`, which is correctly rounded
  on both machines. So the P1 input `x` (`default_rng(285).uniform`, which the probe does not hash) may itself differ between the
  machines, and P1 does not separate a libm difference from an input difference.
- P2: numba's `a*b + c` equals numpy's on both machines (0 of 10000 differ), so no fused multiply-add contraction in numba kernels.
- P3, the first static data: `dn.ellis_dense(2, 30)` differs in 2968 of 3000 elements (largest relative difference 4.4e-13);
  `dn.ellis_rays(2, 200, 0.01)` `Sp` and `Sm` in 298 of 603 elements each, first at (0, 103), largest 6.2e-13.
- P4: `dn.evolve` of those data: the numba and numpy kernels agree with each other on each machine, and differ between the machines in
  116528 of 121203 elements (largest relative difference 1.0).
- P5, #267's `member` stage at h = 0.01, E = 12: the first `dn.ellis_rays` data (N = 4808, the same on both) differ in 9499 (`Sm`)
  and 9524 (`Sp`) of 19236 elements (largest 6.2e-13), and all 300 `row_step` rows differ, from the first.
