# I516b-win: where the two codes part along the last escaping ray (#516, part 2)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/516. Code: main 7c32507 or later,
worktree `C:\Users\nathan\Source\negative-mass-i516b`; `notes/wormhole_evolution/bh_phantom_endstate.py` (code 1) and
`bh_endstate_second.py` (code 2), both with `--dump`. Thresholds p*_h from `I40-dh610` (read only). Kit by the coordinator; the coordinator
does the analysis.

## Why

Part 1 (`I516-win`) found the small holes' least radius r_min not settled by refinement in either code, and the codes 13 % apart at their
finest h (C = 0.2: code 1 0.1235, code 2 0.1395; C = 0.3: 0.0738, 0.0837), while each run is converged in zoom depth. r_min is the least r
along the last escaping ray at the deepest zoom level, the ray that hugs the event horizon. A development run at h = 0.000625 (C = 0.2)
already puts the two codes' minima at different x+ (6.566 and 6.436), and code 2's r_+ at its grid minimum is 0.05, not near 0. This part
stores that ray, r, r_+ and f for x+ in [4.5, 9], from both codes at the same two h, so the analysis can find where they part.

## What runs

| lane | steps | laptop time |
|---|---|---|
| 0 | code 1, h = 0.000078125, C = 0.2 and 0.3; code 1, h = 0.00015625, C = 0.2 and 0.3 | about 1.5 h |
| 1 | code 2, h = 0.000078125, C = 0.2 | about 2.1 h |
| 2 | code 2, h = 0.000078125, C = 0.3 | about 2.1 h |
| 3 | code 2, h = 0.00015625, C = 0.2 and 0.3 | about 1.1 h |

All: phantom, w3 = 0.4, box x+ ≤ 14, x− ≤ 3, rcut 0.02, R = 16, 6 levels, #513's data, `--dump=4.5,9`. Cap 6 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-02)

- D1: every run writes a dump whose least r lies inside the window (not at its ends) and equals the run's r_min within 1e-6 (the dump
  is the ray the reader uses).
- D2: the runs at h = 0.00015625 reproduce part 1's / #514's r_min for the same code and C within 1e-6 (the same computation; checks that
  `--dump` changes nothing).
- Reported, not gated (the analysis): along x+, the first point where the two codes' r on their dumped rays differ by more than 1 % at the
  same h, and the same between the two h of each code; where each ray turns (r_+ = 0) and how many grid points its turn spans.

The runner reports numbers only.

## Run history

Runner: negative-mass-win-i516-me2 (claude-me2). Code worktree `C:\Users\nathan\Source\negative-mass-i516b`, detached at main 7c32507.
Python: `C:\Users\nathan\Source\negative-mass-venv314\Scripts\python.exe`. Launcher `launch\launch516b.ps1` (WMI `Win32_Process.Create` of
`conhost.exe --headless cmd.exe /c laneN.cmd`), log `launch\launch516b.log`.

Launch 2026-12-02 00:53:34 (local).

| lane | queue powershell pid | keepawake powershell pid |
|---|---|---|
| 0 | 656 | 15396 |
| 1 | 23740 | 592 |
| 2 | 10836 | 20984 |
| 3 | 9332 | 8604 |

memsample powershell pid 24780. Steps of each lane as listed by `I516_LIST=1 run_lane.ps1 -Lane N` (the kit's commands, unedited).

End 2026-12-02: lane 3 01:58:38, lane 0 02:17:11, lane 1 02:53:12, lane 2 02:53:55 (their `laneN_done` times); each reads "done". 8 of 8
steps rc 0, 0 stopped, all eight `logs\*.log.err` empty. The keepawakes and memsample ended on their own (`queue.log`, last `memlog.csv`
sample 02:53:54).

Step table, copied by `launch\hist516b.py` (output `launch\hist516b_out.md`). Wall = end minus start in `queue_lane*.log`. Peak GiB =
the largest peak working set the sampler (every 10 s) saw for the step's python child; samples = how many fell inside the step.

| lane | step | start | end | rc | wall s | peak GiB | samples |
|---|---|---|---|---|---|---|---|
| 0 | c1_hD_C0.2 | 2026-12-02T00:53:35 | 2026-12-02T01:27:24 | 0 | 2029 | 0.21 | 400 |
| 0 | c1_hD_C0.3 | 2026-12-02T01:27:24 | 2026-12-02T02:01:41 | 0 | 2057 | 0.18 | 404 |
| 0 | c1_hC_C0.2 | 2026-12-02T02:01:41 | 2026-12-02T02:09:19 | 0 | 458 | 0.16 | 92 |
| 0 | c1_hC_C0.3 | 2026-12-02T02:09:19 | 2026-12-02T02:17:11 | 0 | 472 | 0.15 | 92 |
| 1 | c2_hD_C0.2 | 2026-12-02T00:53:35 | 2026-12-02T02:53:12 | 0 | 7177 | 0.23 | 1414 |
| 2 | c2_hD_C0.3 | 2026-12-02T00:53:35 | 2026-12-02T02:53:55 | 0 | 7220 | 0.23 | 1424 |
| 3 | c2_hC_C0.2 | 2026-12-02T00:53:36 | 2026-12-02T01:26:07 | 0 | 1951 | 0.21 | 384 |
| 3 | c2_hC_C0.3 | 2026-12-02T01:26:07 | 2026-12-02T01:58:38 | 0 | 1951 | 0.17 | 386 |

Last log line of each run (`logs\<step>.log`), in the order of the step table:

```
  class H (b = 0.1556 (far 0.1332, near 0.1779) over 61 rays); x_c 2.3173176614358; ESC rmin 0.121667591899369; T [6.2409375, 6.581406250000001, 6.9232812500000005, 7.276875, 7.78125, 8.2703125, 8.862187500000001]; b 0.1556 (n 61, rms 4.86e-02); 2028 s
  class H (b = 0.0329 (far 0.0298, near 0.0368) over 50 rays); x_c 2.3452768668742; ESC rmin 0.07125121317836408; T [5.671953125, 5.765234375, 5.819921875, 5.953671875, 6.04984375, 6.11578125, 6.490546875]; b 0.0329 (n 50, rms 7.61e-03); 2055 s
  class H (b = 0.1518 (far 0.1319, near 0.1746) over 41 rays); x_c 2.3173175055301; ESC rmin 0.12274241766501937; T [6.239375, 6.4037500000000005, 7.2515625, 7.7748437500000005, 7.6468750000000005, 8.15921875, 8.90421875]; b 0.1518 (n 41, rms 3.25e-02); 457 s
  class H (b = 0.0323 (far 0.0300, near 0.0348) over 51 rays); x_c 2.3452772435592; ESC rmin 0.07135341534938865; T [5.6746875, 5.7240625000000005, 5.8, 5.93, 5.9934375, 6.229843750000001, 6.19953125]; b 0.0323 (n 51, rms 4.41e-03); 471 s
second C 0.2 eps3 -1 h 7.8125e-05: data 218 s, level 0 3684 s, total 7175 s
second C 0.3 eps3 -1 h 7.8125e-05: data 220 s, level 0 3707 s, total 7218 s
second C 0.2 eps3 -1 h 0.00015625: data 113 s, level 0 928 s, total 1950 s
second C 0.3 eps3 -1 h 0.00015625: data 102 s, level 0 923 s, total 1950 s
```

memlog.csv: 712 samples, 2026-12-02T00:53:36 to 2026-12-02T02:53:54, minimum free memory 20.12 GiB.

Dump fields, copied by `launch\dumpsum516b.py` (output `launch\dumpsum516b_out.md`) from each run's json (`runs\`, `runs2\`) and, for
code 1, the last log line. No threshold applied; D1 and D2 are the coordinator's.

| step | h | n | x+ first | x+ last | least r on dump | index | x+ at least r | run's r_min | difference |
|---|---|---|---|---|---|---|---|---|---|
| c1_hD_C0.2 | 7.8125e-05 | 57601 | 4.5000000 | 9.0000000 | 0.121667591899369 | 27258 | 6.6295312 | 0.121667591899369 | 0 |
| c1_hD_C0.3 | 7.8125e-05 | 57601 | 4.5000000 | 9.0000000 | 0.0712512131783641 | 15830 | 5.7367187 | 0.0712512131783641 | 0 |
| c1_hC_C0.2 | 0.00015625 | 28801 | 4.5000000 | 9.0000000 | 0.122742417665019 | 13303 | 6.5785937 | 0.122742417665019 | 0 |
| c1_hC_C0.3 | 0.00015625 | 28801 | 4.5000000 | 9.0000000 | 0.0713534153493886 | 7855 | 5.7273438 | 0.0713534153493886 | 0 |
| c2_hD_C0.2 | 7.8125e-05 | 57601 | 4.5000000 | 9.0000000 | 0.139447325234856 | 24814 | 6.4385937 | 0.139447325234856 | 0 |
| c2_hD_C0.3 | 7.8125e-05 | 57601 | 4.5000000 | 9.0000000 | 0.0837018644754702 | 15234 | 5.6901563 | 0.0837018644754702 | 0 |
| c2_hC_C0.2 | 0.00015625 | 28801 | 4.5000000 | 9.0000000 | 0.139540866387524 | 12216 | 6.4087500 | 0.139540866387524 | 0 |
| c2_hC_C0.3 | 0.00015625 | 28801 | 4.5000000 | 9.0000000 | 0.0784671011897849 | 7723 | 5.7067188 | 0.0784671011897849 | 0 |

r_min of each run beside the stored r_min of the same code, h and C in an earlier raw folder, copied by `launch\refcmp516b.py` (output
`launch\refcmp516b_out.md`). Reference: `I514-win` for code 1 at both h and code 2 at h = 0.00015625, `I516-win` for code 2 at
h = 0.000078125. No threshold applied; D2 is the coordinator's.

| code | h | C | I516b-win r_min | reference | reference r_min | difference | check |
|---|---|---|---|---|---|---|---|
| 1 | hD | 0.2 | 0.121667591899369 | I514-win | 0.121667591899369 | 0 | h, C match |
| 1 | hD | 0.3 | 0.0712512131783641 | I514-win | 0.0712512131783641 | 0 | h, C match |
| 1 | hC | 0.2 | 0.122742417665019 | I514-win | 0.122742417665019 | 0 | h, C match |
| 1 | hC | 0.3 | 0.0713534153493886 | I514-win | 0.0713534153493886 | 0 | h, C match |
| 2 | hD | 0.2 | 0.139447325234856 | I516-win | 0.139447325234856 | 0 | h, C match |
| 2 | hD | 0.3 | 0.0837018644754702 | I516-win | 0.0837018644754702 | 0 | h, C match |
| 2 | hC | 0.2 | 0.139540866387524 | I514-win | 0.139540866387524 | 0 | h, C match |
| 2 | hC | 0.3 | 0.0784671011897849 | I514-win | 0.0784671011897849 | 0 | h, C match |

