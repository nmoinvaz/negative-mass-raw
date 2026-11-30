## Steps

| lane | step | start | end | rc | wall | peak working set GiB (max ws GiB) |
|---|---|---|---|---|---|---|
| 0 | find_D4_l1_box1 | 2026-11-30 06:57:00 | 2026-11-30 09:06:54 | 0 | 2:09:54 | 0.42 (0.36) |
| 0 | k7_D4_l1_box1 | 2026-11-30 09:06:54 | 2026-11-30 10:06:31 | 0 | 0:59:37 | 0.43 (0.35) by elimination |
| 1 | find_D4_l1_box2 | 2026-11-30 06:57:00 | 2026-11-30 14:03:20 | -1 | 7:06:20 | 0.35 (0.30) |
| 2 | find_D4_l2_box3 | 2026-11-30 06:57:00 | 2026-11-30 07:36:17 | 0 | 0:39:17 | 0.37 (0.30) |
| 2 | k7_D4_l2_box3 | 2026-11-30 07:36:17 | 2026-11-30 07:36:17 | 0 | 0:00:00 | none sampled |
| 3 | find_D4_l1_box2b | 2026-11-30 12:20:29 | 2026-11-30 14:03:20 | -1 | 1:42:51 | 0.33 (0.30) |

Steps that never started: k7 of lanes 1 and 3 (their finds were stopped). The rc -1 of lanes 1 and 3 is the exit code their step returned after its processes were ended at 14:03:20; there is no `stopped at 12 h` line. "by elimination": the k7 step's own process is not sampled, so its peak is the largest over sampled processes in its window that belong to no other step's tree.

memlog.csv: 2516 rows, 06:57:06 to 14:03:20, minimum free memory 14.19 GiB (whole machine).

## lane*_done

- lane0_done: `done`
- lane1_done: `stopped by the coordinator: determinant at the float64 floor`
- lane2_done: `done`
- lane3_done: `stopped by the coordinator: determinant at the float64 floor`

## Finds

### D4_l1_box1

log:

```
find D 4 l 1 kf 63 rect [-0.8, 0.1, 0.9118, 1.9]: 1 poles inside
  zero -0.371265760050 +1.414697757800i  (res 3.3e-09, it 3, in-cell True)
zeros: [(np.float64(-0.37126576), np.float64(1.4146977578))] unresolved [] evals 253 max tail 8.5e-18
```

events in `zeros/D4_l1_box1.jsonl`: {'poles': 1, 'cell': 18, 'zero': 1, 'done': 1}

- {"ev": "zero", "re": -0.37126576004998235, "im": 1.4146977578002118, "res": 3.2772399076118294e-09, "it": 3, "inside": true, "t": "2026-11-30 09:06:54"}
- {"ev": "done", "n_zero": 1, "bad": [], "neval": 253, "maxtail": 8.545963494378244e-18, "t": "2026-11-30 09:06:54"}

evaluations in `zeros/D4_l1_box1_evals.jsonl`: 253; ld[0] from 190.79 to 403.55; max tail 8.55e-18; last: mu [-0.321875, 1.4059], ld [301.4078612635013, 1330.296966500753]

### D4_l1_box2

log:

```
find D 4 l 1 kf 63 rect [-3.0, -1.9, -0.9118, 0.9118]: 0 poles inside
```

events in `zeros/D4_l1_box2.jsonl`: {'poles': 1}


evaluations in `zeros/D4_l1_box2_evals.jsonl`: 1400; ld[0] from -265.02 to -67.01; max tail 6.77e-18; last: mu [-2.4529541015625003, 0.9118], ld [-186.4322940132331, 1386.6757155707269]

### D4_l1_box2b

log:

```
find D 4 l 1 kf 63 rect [-3.0, -1.9, -0.85, 0.85]: 0 poles inside
```

events in `zeros/D4_l1_box2b.jsonl`: {'poles': 1}


evaluations in `zeros/D4_l1_box2b_evals.jsonl`: 344; ld[0] from -267.15 to -67.21; max tail 6.73e-18; last: mu [-2.8532348632812496, 0.85], ld [-245.0317732497465, 1400.7326215088071]

### D4_l2_box3

log:

```
find D 4 l 2 kf 63 rect [-2.0, -1.2, -0.9118, 0.9118]: 0 poles inside
zeros: [] unresolved [] evals 96 max tail 6.7e-18
```

events in `zeros/D4_l2_box3.jsonl`: {'poles': 1, 'cell': 1, 'done': 1}

- {"ev": "done", "n_zero": 0, "bad": [], "neval": 96, "maxtail": 6.7207677203096764e-18, "t": "2026-11-30 07:36:17"}

evaluations in `zeros/D4_l2_box3_evals.jsonl`: 96; ld[0] from 557.92 to 746.34; max tail 6.72e-18; last: mu [-2.0, 0.02849375], ld [558.0874788181256, 1313.6604174259169]

## k7

### k7_D4_l1_box1.log

```
1 zero(s) inside: [(-0.37126576004998235, 1.4146977578002118)]
run: <venv>/Scripts\python.exe ghost_indep_search.py k7 --D=4 --ell=1 --zero -0.37126576004998235 1.4146977578002118 --raw=<raw>
  base         -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (287 s)
  xm0.4        -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (323 s)
  xm0.6        -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (519 s)
  u0=0.3,K80   -0.371265760050 +1.414697757800i  tail 4.0e-07  NOT USED  (284 s)
  K60          -0.371265760050 +1.414697757800i  tail 1.4e-32  used  (452 s)
  x0=1e-7      -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (443 s)
  rtol1e-11    -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (288 s)
  rtol1e-13    -0.371265760050 +1.414697757800i  tail 7.7e-18  used  (454 s)
  kf51         -0.371265759628 +1.414697754285i  tail 2.6e-21  used  (241 s)
  kf57         -0.371265760002 +1.414697757336i  tail 1.7e-19  used  (283 s)
K7 spread over 9 variations: 3.541e-09  (bar 1e-7: resolved)
```

### k7_D4_l2_box3.log

```
0 zero(s) inside: []
```

