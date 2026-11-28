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
- **p*ₕ bisections of A1, launch 13:25:16** (queue pid 21052, three lanes, `logs\pstar_lane<L>.log`, code c4c8b7c, one thread
  each, below-normal): 18 `pstar` stages, 18 of 18 rc 0, 70 to 76 s at h = 0.01 and 259 to 318 s at h = 0.005. `all 3 lanes ended`
  13:43:33 (18.3 min, `pstar_done`), `keep-awake end` 13:43:46. Every bisection ended with hi - lo = 5.68e-15, no stop, 44 runs. The
  noise-free p*ₕ (`runs\n0_s0\G_B0.1\h<H>\pstar\summary.json`) lies above #267's stored one: at h = 0.01 by 5.7e-15 (one bracket
  step), at h = 0.005 by 1.14e-13. Before the launch, the probe was rerun with its input hashed (`probe_win3`, `probe_win3.log`,
  exit 0; `compare` against the stored Mac probe into `probe_compare3.txt`, exit 1): Windows `P1.x` = b5b2e5e468890b0b; the stored
  Mac probe has no `P1.x`, so that line reads `None | b5b2e5e468890b0b` until the Mac side is rerun.
- **The 36 groups at each realization's own p*ₕ (A2), launch 13:47:40** (queue pid 10396, three lanes, `logs\self_lane<L>.log`, code
  443e25b, `--pstar=self --runs=runs_self`, one thread each, below-normal; output under `runs_self\`). 72 stages, 72 of 72 rc 0 in
  one launch: `job` 31 to 34 s at h = 0.005 and 9 to 11 s at h = 0.01, `member` 91 to 99 s and 49 to 61 s. `all 3 lanes ended` and
  `keep-awake end` 14:06:40 (19.0 min, `self_done`). Counts, from a scratch script with the logic of `check_runs.py` minus the
  #267 gate (`check_runs.py` itself reads `runs\` only): 36 of 36 groups have `chain/series.npz`, `chain/summary.json`,
  `member/member.json` and `member/locus.npz`; the last rc of all 72 stages is 0; every pair collapses on the - side and expands on
  the + side; stage time 18.9 to 19.0 min per lane.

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

## Amendment A1 (coordinator, 2026-11-28, after the gate fired; no noisy result read yet)

**Cause of the failed gate.** `settled_mass_rn_probe.py` (wip/i285-roundoff-scatter c6ac2d0; `I285-mac/probe_mac`, `probe_win`,
`probe_compare.txt`): numpy 2.5.4, scipy 1.18.1 and numba 0.68.1 on both machines, each machine reproduces itself bit for bit, numba's
a*b + c equals numpy's on both (no contraction). The two machines part at the first static solve: `dn.ellis_dense` (scipy's DOP853 on
a right-hand side with `y ** (2n - 1)` and `y ** n`) differs by up to 4.4e-13 relative, so every data differs (6.2e-13) and every
evolution after it. The cause is the platform's math library (arm64 macOS against x86-64 Windows), not the scripts: a noise-free run
on another machine is another roundoff realization, of a different kind (smooth in the data, about 40 times the per-node size of
U = 64). The gate as written cannot hold across machines; it held on the Mac (pilot).

**What changes.** The runs of record stay as they are. Their p*ₕ is the Mac's, so each laptop run sits at the Mac's p*ₕ ∓ δ while
the laptop's own threshold may differ by a few 1e-14 (a Mac pilot: one U = 64 realization moves p*ₕ at h = 0.01 by −2.8e-14, 3 % of
δ = 1e-12). Added, before any noisy result is read: `jobs_pstar.txt`, 18 bisections with the same code (`settled_mass_rn_jobs.py`
c4c8b7c, groups "U S H pstar"): the noise-free p*ₕ and the eight U = 64 realizations' p*ₕ at h = 0.01 and 0.005, into
`runs/n<U>_s<S>/G_B0.1/h<H>/pstar`. Launch `run_pstar.ps1` as `run_lanes.ps1` (end marker `pstar_done`). On the Mac, the noise-free
bisection at h = 0.01 equals #267's stored p*ₕ (lo and hi; only `secs` differs).

**The analysis, as amended.** Per (δ, h): the noisy realizations' t_dep, r_th, γ₁ and plateau, mean and sample standard deviation
(unchanged); the laptop's noise-free values against #267's; and the offsets p*ₕ(laptop) − p*ₕ(Mac) and the p*ₕ scatter of the eight
realizations, read as a shift of the effective δ (δ_eff = δ ± offset on the − and + sides). The issue's question is answered as
declared, with the realization scatter as measured.

## Amendment A2 (coordinator, 2026-11-28, after the bisections; no noisy departure, member or plateau read yet)

**The bisections** (`jobs_pstar.txt`, 18 of 18 rc 0): this laptop's noise-free p*ₕ is above the Mac's by 5.7e-15 at h = 0.01 (one
bracket step) and 1.14e-13 at h = 0.005 (11 % of δ = 1e-12). The eight U = 64 realizations span 1.02e-13 (h = 0.01) and 9.7e-14
(h = 0.005). So a run at the Mac's p*ₕ ∓ δ sits at a distance from its own threshold that differs from δ by up to about 10 %.

**The probe's P1, read again.** With the input hashed (P1.x, c4c8b7c), the input itself differs: `default_rng(285).uniform(0.1, 10,
1e5)` is b5b2e5e468890b0b here and ee9bb27af0ef404f on the Mac, so P1's ufunc hashes do not isolate the math library. The cause
stated in A1 is widened accordingly: the two machines' compiled arithmetic differs (numpy's own uniform transform already does, by
contraction, BLAS or libm), and the first static solve is where the runs part. The conclusion of A1 stands: a different machine is a
different roundoff realization, and the scripts are not at fault.

**Added: each realization at its own threshold.** #267 bisected p*ₕ and evolved p*ₕ ∓ δ on one machine, so its runs are
self-consistent; the runs of record mix the threshold's scatter into t_dep. `jobs_self.txt` (the 36 groups of `jobs.txt`) runs the
same chain and member stages with `--pstar=self` (each realization's own bisection, `runs/n<U>_s<S>`) into `runs_self/`
(`settled_mass_rn_jobs.py` 443e25b; launcher `run_self.ps1`, end marker `self_done`). Mac pilot: noise-free at h = 0.01, E = 12 with
its own bisection reproduces #267's `chain/series.npz` and `member/locus.npz` bit for bit.

**The analysis, as amended.** As A1, for both sets: the runs of record (at the Mac's p*ₕ) and `runs_self` (at each realization's own
p*ₕ). The issue's question is answered with the `runs_self` scatter, since #267's runs are of that kind; the runs of record's scatter
is reported beside it, with the part the threshold explains.

## Amendment A3 (coordinator, 2026-11-28; the analysis, written and run on a dry folder before any noisy result was read)

`notes/wormhole_evolution/settled_mass_rn_analysis.py` (2bb8d2d), with #267's `member_at` (ε = 1e-3, the pair's mean) and
`summary_g` (the plateau) unchanged. Checks: CTRL (#267's stored runs at δ = 1e-11, 1e-12, both h, give its printed t_dep, r_th,
γ₁ and its two RH plateau differences to half a unit of the last digit), PLANT (eight copies of one group: spread 0; 1 … 8:
sd √6), COUNT (72 groups). Mutations, run on a dry folder of #267's runs entered as every realization: eps10 fails CTRL,
drop_seed fails COUNT, std_pop fails PLANT, each alone (`I285-mac/dry/`).
The issue's question, as answered: σ_Δ = sqrt(s₀.₀₁² + s₀.₀₀₅²), s the sample standard deviation of the eight `runs_self`
realizations' t_dep at δ = 1e-12; #267's h-difference (+0.0506) is "within" if it is at most 2 σ_Δ, "beyond" otherwise. The runs of
record's σ_Δ is printed beside it.
