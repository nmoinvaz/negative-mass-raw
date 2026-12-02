# I97-win: the box-free s_min of the Alcubierre Witten operator to 40 v_c, certified per sector (#97)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/97. Code: main 36cbf61 or later,
`notes/warp/zero_modes_sectors.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i97`. Kit by the coordinator; the
coordinator does the analysis, and #98 fits the decay from these samples.

## Why

#69 found no real zero mode of the warp's Witten operator up to 10 v_c, and the box-free check of its review (check69.py, #69's closing
comment) gave s_min = 0.6568, 0.3476, 0.2217 at v/v_c = 1, 4, 10 for σR = 2 (0.6825, 0.3773, 0.2527 for σR = 4), the minimum at m = ½ and
−v, still falling at 10 v_c (`notes/warp/zero_modes.md`). This kit scans each J_z sector to 40 v_c and certifies every v in between.

## Method (in the script's docstring)

s_min(v) = inf ‖(S − vM)ψ‖/‖Sψ‖ on the cubic B-spline subspace of check69.py (an upper bound on the continuum value). Certificate: for any ψ,
‖(S − v′M)ψ‖ ≥ ‖(S − vM)ψ‖ − |v′ − v| ‖Mψ‖ and ‖Mψ‖ ≤ L ‖Sψ‖ with L = √λ_max(G̃) exact on the subspace, so s_min(v′) ≥ s_min(v) − L|v′ − v|.
Each step goes to v + (s_min(v) − 10⁻³)/L, so every v between samples has s_min > 10⁻³. s_min at a sample: Lanczos (random start,
three eigenvalues), checked against the dense solver at every 20th sample and at the scan's minimum. On the Mac, Lanczos matched dense to
3e-13 at ten points of σR = 2, and the dry runs reproduced check69's 0.65682 and 0.34757 at v/v_c = 1 and 4.

## What runs

| lane | steps |
|---|---|
| 0 | `planted`; mutation scans `mut_half` (σR = 2, m = ½, −v, to 10 v_c, τ doubled) and `mut_lip` (to 4 v_c, L shrunk 20-fold); σR = 4, m = ½, −v; σR = 2, m = 3/2 and 5/2, −v |
| 1 | σR = 4, m = ½, +v; σR = 2, m = 3/2 and 5/2, +v |
| 2 | σR = 4, m = 3/2, −v and +v; σR = 2, m = ½, +v |
| 3 | σR = 4, m = 5/2, −v and +v; σR = 2, m = ½, −v |

Discretization as check69.py: h = 0.1 (σR = 2) or 0.05 (σR = 4) to r = 4, then ×1.15 to r = 800; 24 θ intervals; n = 4784 (σR = 2, m = ½)
and 7124 (σR = 4). On the Mac (multithreaded BLAS) a scan to 4 v_c took 1.5 min at σR = 2 and one to 2 v_c 5 min at σR = 4; on the laptop at
one thread per lane a full σR = 4 scan may take several hours. Memory about 3 GB per σR = 4 process. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

    python3 zero_modes_sectors.py report --raw=<this folder>
    python3 zero_modes_sectors.py report --raw=<this folder> --dir=mut_half --to=10      (must fail C69)
    python3 zero_modes_sectors.py report --raw=<this folder> --dir=mut_lip --to=4        (must fail LIP)

- PL: `planted` exits 0 (P1 s_min(±i) < 10⁻³ for τ = 6/(1 + r²); P2 its real-v s_min above 0.5; P3 the quadratic-eigenvalue certificate
  at small n finds roots near ±i and no real root in [−3, 3]).
- CERT: every scan reaches 40 v_c and each step lies inside its certified cone (s_min > 10⁻³ for every |v| ≤ 40 v_c, on the subspace).
- LIP: no measured slope between samples exceeds the claimed L.
- LZ: Lanczos equals the dense solver within 10⁻⁹ wherever both ran.
- C69: at v/v_c = 1, 4, 10, the minimum over m = ½, 3/2, 5/2 and sign equals check69's value within 10⁻³ (#97's "agree with the review's
  box-free values").
- SECT: the top sector, m = 5/2, exceeds the lower sectors' least s_min by 0.05 at every sampled v (#97's margin, stated now). If it fails,
  sector 7/2 is added in a follow-up run before the sector sum is claimed.
- Mutations: `mut_half` fails C69 and `mut_lip` fails LIP.
- Reported: the least s_min over everything and where; the samples s_min(v) per sector and sign (for #98).

The runner reports numbers only.

## Run history

### Launch

2026-12-02 10:59:39, surface-laptop-4 (Windows, 4 cores), claude-me2 account. Code: worktree `negative-mass-i97`,
detached at main 36cbf61; python `negative-mass-venv314`. Four lanes (`run_lane.ps1 -Lane 0` to `-Lane 3`), one keepawake per lane and
one memsample, each through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>` (`launch\launch97.ps1`; its record
is `launch\launch97.log`). One thread per lane, below-normal priority.

| lane | queue powershell pid | keepawake powershell pid | first step pid |
|---|---|---|---|
| 0 | 22680 | 2648 | 9320 (`planted`) |
| 1 | 26004 | 9940 | 25152 |
| 2 | 8228 | 26152 | 9520 |
| 3 | 23140 | 20988 | 7444 |

memsample powershell pid 11520. Free memory 21.5 GiB and load 5 % before the launch.
