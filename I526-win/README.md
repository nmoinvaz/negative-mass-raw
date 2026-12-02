# I526-win: s_min of the Alcubierre Witten operator in sectors 7/2 and 9/2, and m = ½ to 100 v_c at three discretizations (#526)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/526. Code: main f6d2319 or later,
`notes/warp/zero_modes_sectors.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i526`. Reads `I97-win` (read
only). Kit by the coordinator; the coordinator does the analysis.

## Why

#97 certified s_min(v) > 10⁻³ on the subspace for |v| ≤ 40 v_c in sectors m = ½, 3/2, 5/2 (`notes/warp/zero_modes_sectors.md`). Its
declared sector check (SECT) failed, at v = 0, where every sector has s_min = 1, and its README's rule for a failed SECT is that sector
7/2 is computed before any statement about all sectors. This kit computes 7/2 and 9/2. It also carries the least sector, m = ½ with −v,
to 100 v_c at both σR, for #98's fit of the decay, with two finer discretizations at σR = 2 to bound what the discretization does there.

## What runs

| lane | steps |
|---|---|
| 0 | `runs7`: σR = 2, m = 7/2 and 9/2, both signs, to 40 v_c; then `runs100`: σR = 2, m = ½, −v, to 100 v_c |
| 1 | `runs7`: σR = 4, m = 7/2 and 9/2, both signs, to 40 v_c; then `res_rout`: σR = 2, m = ½, −v, to 100 v_c with r_out = 1600 |
| 2 | `runs100`: σR = 4, m = ½, −v, to 100 v_c |
| 3 | `res_nth`: σR = 2, m = ½, −v, to 100 v_c with 32 θ intervals |

The 100 v_c scans sample v/v_c = 40 and 70 exactly (`--at=40,70`) besides 1, 4 and 10. Discretization otherwise as #97 (check69.py's).
Estimates from #97's rates on the laptop: lane 0 about 2.2 h, lane 1 about 2.8 h, lane 2 about 3.5 h, lane 3 about 3 h; memory at most
about 3.5 GB per process. Cap 14 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

From the raw repository's root (note: the root, not this folder, since the report also reads `I97-win/runs`):

    python3 zero_modes_sectors.py report526 --raw=<raw root>
    python3 zero_modes_sectors.py report526 --raw=<raw root> --mutate=swap_m      (must fail ORDER)
    python3 zero_modes_sectors.py report526 --raw=<raw root> --mutate=res_off     (must fail RES)

- CERT: all 16 scans reach their end (40 or 100 v_c) and every step lies inside its certified cone (s_min > 10⁻³ throughout, on the
  subspace).
- LIP: no measured slope between samples exceeds the claimed L. LZ: Lanczos equals the dense solver within 10⁻⁹ wherever both ran.
- ORDER: at every sampled v in [v_c, 40 v_c], for each σR and sign, s_min rises strictly with m = ½, 3/2, 5/2, 7/2, 9/2 (m ≤ 5/2 from
  `I97-win`). MARG: m = 7/2 and 9/2 exceed m = ½ of the same sign by 0.05 at every such v. If ORDER or MARG fails, no statement is made
  about sectors beyond those computed.
- X40: each 100 v_c scan's sample at 40 v_c equals #97's within 10⁻⁹ (same code and discretization).
- RES: the r_out = 1600 and 32-θ scans equal the default within 1 % at v/v_c = 10, 40, 70 and 100. If RES fails at some v, #98's fit
  uses the default scan only up to the last v where RES holds.
- Reported, not gated: the least s_min, and s_min at 40, 70 and 100 v_c.

The runner reports numbers only.

## Run history

### Launch

Launch 2026-12-02 12:27:33 on surface-laptop-4 (session negative-mass-win-i526-me2), by `launch/launch526.ps1`: each lane is
`run_lane.ps1 -Lane N` started through WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c laneN.cmd`, with one
`keepawake.ps1` per lane (given the lane's powershell pid) and one `memsample.ps1`. Code worktree `negative-mass-i526`, detached at
main f6d2319. `I526_LIST=1` listed every lane's steps as the table above gives them. The first four steps started at 12:27:34 to
12:27:35 (`queue_lane<L>.log`).

| lane | conhost | cmd | lane powershell | keepawake conhost | keepawake powershell |
|---|---|---|---|---|---|
| 0 | 8392 | 16768 | 172 | 16096 | 20416 |
| 1 | 21408 | 25456 | 2936 | 10800 | 11288 |
| 2 | 25468 | 4972 | 16040 | 22204 | 14464 |
| 3 | 22936 | 13508 | 2400 | 11372 | 8968 |

memsample: conhost 1844, powershell 12220. Launch record: `launch/launch526.log`.
