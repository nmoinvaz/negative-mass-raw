# I514-win: the least horizon radius of the small holes a phantom pulse leaves, in both codes (#514)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/514. Code: main 0aa842c or later,
worktree `C:\Users\nathan\Source\negative-mass-i514`; the coordinator's `notes/wormhole_evolution/bh_phantom_endstate.py` (code 1) and
`bh_endstate_second.py` (code 2, the independent code of `I513-mac-review`). Thresholds p*_h from `I40-dh610` (read only). Kit by the
coordinator; the coordinator does the analysis.

## Why

#513 (`notes/wormhole_evolution/bh_phantom_endstate.md`) found that no phantom pulse with C ≤ 0.5 removes the black hole's horizon. The
least radius r_min of the small holes it leaves (C ≥ 0.19) is uncertain by up to 20 %:

| C | code 1, h = 0.000625 | 0.0003125 | 0.00015625 | code 2, h = 0.000625 | 0.0003125 (diagnostic) |
|---|---|---|---|---|---|
| 0.19 | 0.18594 | 0.16521 | | | |
| 0.2 | 0.12409 | 0.12348 | 0.12274 | 0.14914 | 0.13470 |
| 0.25 | 0.07914 | 0.08890 | | | |
| 0.3 | 0.07157 | 0.07175 | 0.07135 | 0.07519 | 0.07806 |
| 0.5 | 0.09271 | 0.09377 | 0.09661 | | |

(From I513-win and I513-mac-review.)

## What runs

| lane | steps |
|---|---|
| 0 | code 1 at h = 0.00015625 for C = 0.19, 0.2, 0.25, 0.3, 0.5; code 1 at h = 0.000078125 for C = 0.19, 0.2; code 2 at h = 0.00015625 for C = 0.3 |
| 1 | code 1 at h = 0.000078125 for C = 0.25, 0.3, 0.5; code 2 at h = 0.00015625 for C = 0.5 |
| 2 | code 2 at h = 0.0003125 for the five C; code 2 at h = 0.00015625 for C = 0.19 |
| 3 | code 2 at h = 0.00015625 for C = 0.2, 0.25 |

All runs: phantom (eps3 = −1), box x+ ≤ 14, x− ≤ 3, rcut 0.02, R = 16, 6 levels, #513's data. Code 1 writes `runs\`, code 2 `runs2\`.
Laptop times from I513-win: code 1 about 8 min at h = 0.00015625, so about 30 min at 0.000078125; code 2 about 15 min at 0.0003125 and
about 1 h at 0.00015625. Each lane should end within 3 h. Cap 6 h per step. Memory is small (both codes keep two rows).

## Criteria (declared by the coordinator before the runs, 2026-12-01)

- CONV1: code 1's r_min at h = 0.00015625 and 0.000078125 agree within 2 % for each C.
- CONV2: code 2's r_min at h = 0.0003125 and 0.00015625 agree within 2 % for each C.
- XC: at each code's finest h (code 1 0.000078125, code 2 0.00015625), the two r_min agree within 2 % for each C.
- CLS: every run reads H (a horizon remains) by #513's rule.
- Mutation: `bh_phantom_endstate.py analyze --raw=<this folder> --mutate=rmin_scale` fails CONV1.
- Reported, not gated: r_min against h for both codes; the order of convergence where three h exist (code 1: 0.0003125 from I513-win,
  0.00015625, 0.000078125); x+ at r_min and b.
- If CONV1 and CONV2 pass and XC fails, the two codes converge to different limits: that stops the use of r_min until the cause is known.
  If a CONV fails, r_min is reported with the spread over h as its error bar, and the cause is a follow-up.

The runner reports numbers only.

## Run history

Runner: negative-mass-win-i514-me2 (claude-me2 account) on surface-laptop-4 (Windows 11, 4 cores, 8 logical CPUs). Code worktree
`C:\Users\nathan\Source\negative-mass-i514`, detached at main 0aa842c. Python: `negative-mass-venv314` (3.14.10), set by `run_lane.ps1`. Kit
`I514-win` at 8daaf178, used unedited. Times are local (the laptop's clock), from `queue_lane<L>.log`.

Launch 2026-12-01 14:14:58 by `launch\launch514.ps1` (log `launch\launch514.log`): four lanes, each `run_lane.ps1 -Lane L` in a `.cmd`
started by WMI `Win32_Process.Create` of `conhost.exe --headless cmd.exe /c <file>`; one `keepawake.ps1 -QueuePid <lane powershell pid>`
per lane (no power setting changed); one `memsample.ps1`.

| process | conhost pid | cmd pid | powershell pid |
|---|---|---|---|
| lane 0 | 14568 | 10228 | 22508 |
| lane 1 | 14376 | 25288 | 18316 |
| lane 2 | 8432 | 11080 | 3604 |
| lane 3 | 24764 | 13092 | 2500 |
| keepawake 0 (queue pid 22508) | 3516 | - | 3368 |
| keepawake 1 (queue pid 18316) | 12876 | - | 11020 |
| keepawake 2 (queue pid 3604) | 9056 | - | 18764 |
| keepawake 3 (queue pid 2500) | 17904 | - | 23196 |
| memsample | 22716 | - | 4820 |

Ends: lane 3 15:19:49, lane 2 15:29:01, lane 1 16:30:19, lane 0 16:35:50. All four `lane<L>_done` files read `done`. The keepawake
processes logged their ends in `queue.log` at 15:20:01, 15:29:01, 16:30:32 and 16:36:01. The memsample ended when all four done files
existed; its last sample is 16:35:50.

Result: 20 of 20 steps rc 0, none stopped at 6 h, all 20 `logs\*.log.err` files empty. 10 files in `runs\` (code 1, h = 0.00015625
`hC_*` and 0.000078125 `hD_*`, five C each) and 10 in `runs2\` (code 2, h = 0.0003125 `sc_hB_*` and 0.00015625 `sc_hC_*`, five C each).

Step table (copied by `launch\hist514.py` from `queue_lane*.log`, `memlog.csv` and `logs\*.log`). Wall is end minus start, in s. Peak is
the largest `PeakWorkingSet64` the sampler (every 10 s) saw for the step's python child. Samples counts the launcher and its child as
separate rows of `memlog.csv`.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | c1_hC_C0.19 | 2026-12-01T14:14:59 | 2026-12-01T14:23:28 | 0 | 509 | 0.17 | 100 |
| 0 | c1_hC_C0.2 | 2026-12-01T14:23:28 | 2026-12-01T14:32:11 | 0 | 523 | 0.15 | 102 |
| 0 | c1_hC_C0.25 | 2026-12-01T14:32:11 | 2026-12-01T14:40:50 | 0 | 519 | 0.15 | 102 |
| 0 | c1_hC_C0.3 | 2026-12-01T14:40:51 | 2026-12-01T14:49:31 | 0 | 520 | 0.15 | 102 |
| 0 | c1_hC_C0.5 | 2026-12-01T14:49:32 | 2026-12-01T14:58:28 | 0 | 536 | 0.15 | 106 |
| 0 | c1_hD_C0.19 | 2026-12-01T14:58:28 | 2026-12-01T15:32:28 | 0 | 2040 | 0.19 | 402 |
| 0 | c1_hD_C0.2 | 2026-12-01T15:32:28 | 2026-12-01T16:06:26 | 0 | 2038 | 0.19 | 402 |
| 0 | c2_hC_C0.3 | 2026-12-01T16:06:26 | 2026-12-01T16:35:50 | 0 | 1764 | 0.17 | 348 |
| 1 | c1_hD_C0.25 | 2026-12-01T14:14:59 | 2026-12-01T14:49:18 | 0 | 2059 | 0.18 | 406 |
| 1 | c1_hD_C0.3 | 2026-12-01T14:49:18 | 2026-12-01T15:23:56 | 0 | 2078 | 0.18 | 408 |
| 1 | c1_hD_C0.5 | 2026-12-01T15:23:56 | 2026-12-01T15:58:30 | 0 | 2074 | 0.19 | 410 |
| 1 | c2_hC_C0.5 | 2026-12-01T15:58:30 | 2026-12-01T16:30:19 | 0 | 1909 | 0.17 | 376 |
| 2 | c2_hB_C0.19 | 2026-12-01T14:14:59 | 2026-12-01T14:23:29 | 0 | 510 | 0.17 | 102 |
| 2 | c2_hB_C0.2 | 2026-12-01T14:23:29 | 2026-12-01T14:31:52 | 0 | 503 | 0.14 | 98 |
| 2 | c2_hB_C0.25 | 2026-12-01T14:31:52 | 2026-12-01T14:40:19 | 0 | 507 | 0.14 | 100 |
| 2 | c2_hB_C0.3 | 2026-12-01T14:40:19 | 2026-12-01T14:48:47 | 0 | 508 | 0.14 | 100 |
| 2 | c2_hB_C0.5 | 2026-12-01T14:48:47 | 2026-12-01T14:57:28 | 0 | 521 | 0.14 | 102 |
| 2 | c2_hC_C0.19 | 2026-12-01T14:57:28 | 2026-12-01T15:29:01 | 0 | 1893 | 0.17 | 372 |
| 3 | c2_hC_C0.2 | 2026-12-01T14:15:00 | 2026-12-01T14:47:03 | 0 | 1923 | 0.17 | 380 |
| 3 | c2_hC_C0.25 | 2026-12-01T14:47:03 | 2026-12-01T15:19:49 | 0 | 1966 | 0.17 | 386 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
  class H (b = 0.2225 (far 0.1992, near 0.2436) over 60 rays); x_c 2.3131667911960; ESC rmin 0.15748986674176843; T [6.2523437500000005, 6.7625, 7.4301562500000005, 8.11171875, 8.77640625, 9.99234375, 10.086718750000001]; b 0.2225 (n 60, rms 4.92e-02); 509 s
  class H (b = 0.1518 (far 0.1319, near 0.1746) over 41 rays); x_c 2.3173175055301; ESC rmin 0.12274241766501937; T [6.239375, 6.4037500000000005, 7.2515625, 7.7748437500000005, 7.6468750000000005, 8.15921875, 8.90421875]; b 0.1518 (n 41, rms 3.25e-02); 522 s
  class H (b = 0.0557 (far 0.0478, near 0.0652) over 55 rays); x_c 2.3335362445517; ESC rmin 0.08750917957044214; T [5.7796875000000005, 5.86046875, 6.07140625, 6.1878125, 6.354843750000001, 6.5551562500000005, 6.92796875]; b 0.0557 (n 55, rms 1.71e-02); 518 s
  class H (b = 0.0323 (far 0.0300, near 0.0348) over 51 rays); x_c 2.3452772435592; ESC rmin 0.07135341534938865; T [5.6746875, 5.7240625000000005, 5.8, 5.93, 5.9934375, 6.229843750000001, 6.19953125]; b 0.0323 (n 51, rms 4.41e-03); 520 s
  class H (b = 0.0304 (far 0.0329, near 0.0300) over 52 rays); x_c 2.3703095293278; ESC rmin 0.09661001492097528; T [5.49875, 5.51328125, 5.565, 5.645625, 5.83375, 5.81328125, 5.96203125]; b 0.0304 (n 52, rms 3.91e-03); 535 s
  class H (b = 0.2166 (far 0.1976, near 0.2463) over 49 rays); x_c 2.3131685287203; ESC rmin 0.15336305904147288; T [6.4535937500000005, 7.273515625, 7.5863281250000005, 8.011796875, 8.830625, 9.594140625, 10.532734375]; b 0.2166 (n 49, rms 5.17e-02); 2039 s
  class H (b = 0.1556 (far 0.1332, near 0.1779) over 61 rays); x_c 2.3173176614358; ESC rmin 0.121667591899369; T [6.2409375, 6.581406250000001, 6.9232812500000005, 7.276875, 7.78125, 8.2703125, 8.862187500000001]; b 0.1556 (n 61, rms 4.86e-02); 2038 s
second C 0.3 eps3 -1 h 0.00015625: data 101 s, level 0 898 s, total 1763 s
  class H (b = 0.0705 (far 0.0531, near 0.0922) over 63 rays); x_c 2.3335353559651; ESC rmin 0.08901818356656854; T [5.7777343750000005, 5.891328125, 6.11796875, 6.30671875, 6.568671875, 6.849140625, 7.12984375]; b 0.0705 (n 63, rms 3.99e-02); 2058 s
  class H (b = 0.0329 (far 0.0298, near 0.0368) over 50 rays); x_c 2.3452768668742; ESC rmin 0.07125121317836408; T [5.671953125, 5.765234375, 5.819921875, 5.953671875, 6.04984375, 6.11578125, 6.490546875]; b 0.0329 (n 50, rms 7.61e-03); 2077 s
  class H (b = 0.0281 (far 0.0314, near 0.0267) over 50 rays); x_c 2.3703097380535; ESC rmin 0.09372224885407267; T [5.509921875, 5.5146875, 5.652890625, 5.66078125, 5.73140625, 5.84890625, 5.8969531250000005]; b 0.0281 (n 50, rms 4.03e-03); 2073 s
second C 0.5 eps3 -1 h 0.00015625: data 98 s, level 0 905 s, total 1908 s
second C 0.19 eps3 -1 h 0.0003125: data 53 s, level 0 219 s, total 508 s
second C 0.2 eps3 -1 h 0.0003125: data 50 s, level 0 216 s, total 503 s
second C 0.25 eps3 -1 h 0.0003125: data 51 s, level 0 215 s, total 505 s
second C 0.3 eps3 -1 h 0.0003125: data 52 s, level 0 214 s, total 507 s
second C 0.5 eps3 -1 h 0.0003125: data 53 s, level 0 222 s, total 520 s
second C 0.19 eps3 -1 h 0.00015625: data 105 s, level 0 920 s, total 1892 s
second C 0.2 eps3 -1 h 0.00015625: data 104 s, level 0 915 s, total 1922 s
second C 0.25 eps3 -1 h 0.00015625: data 105 s, level 0 939 s, total 1965 s
```

memlog.csv: 833 samples, 2026-12-01T14:15:00 to 2026-12-01T16:35:50, minimum free memory 18.56 GiB.
