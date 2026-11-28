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
