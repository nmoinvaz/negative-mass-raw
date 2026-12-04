# I547-rpi5: search for the compact star's l = 3 zeros at alpha_0 = 1.30 without #6's starts

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/547 (continues #544). Code: branch `wip/i547-ell3-search` of
nmoinvaz/negative-mass, `phase2/nonradial/indep_ell3_547*`. `indep_ell3_544.py` (driver), `indep_ell3_544_record.py`,
`indep_polar501.py` and the other #544 scripts are used unchanged; `polar_solver.py`, `compact_polar*.py`, `winding2*.py`
and the #366 to #520 scripts are not imported. Copies of the run scripts are in `scripts/`. Every run is a log in
`logs/<stage>/<tag>.log` or `dev/<tag>.log` (first line: UTC time, commit, command; last line: `exit N`); no log is
overwritten. Prose wrapped at about 120 characters. Status word: *numerical evidence*; nothing here is proved or certified.

Written 2026-12-04, before any run of record. The development run (`dev/`) came first and sizes the grid.

## The question

#544 found both of #6's l = 3 zeros at alpha_0 = 1.30 with #501's solver, but every start was within 0.005 of #6's value.
Here the starts are a grid that does not use #6's values. Does the grid find both zeros, and does it find any other
zero of the l = 3 problem at (L, N) = (50, 451) in 0 <= Re s <= 0.01, 0.01 <= Im s <= 1?

#6's zeros are the reference for K only. No start comes from them.

| name | s6 (reference, not a start) |
|---|---|
| lower zero | +4.180442908036e-05 + 3.96934436269914e-02 i |
| upper zero | +1.360884921062253e-06 + 0.2587111372965832 i |

#544's (50, 451) cell values (snapshot star, `true1`), read from its logs by `indep_ell3_544_record.Rec`, are 3.7e-10 and
3.8e-10 from these. A start "finds" a known zero when it converges to within KBAR = 1e-8 of that cell value.

## The solver and a start

The driver is `indep_ell3_544.py` unchanged, called with `--ell 3 --L 50 --N 451 --tail true1 --starts <list>`: #501's
bordered Newton in s on the collocation matrix, the snapshot star `I6-mac/stars/snap/star_a1.3000.npz`, double
precision, one BLAS thread. The initial vector is the smallest right singular vector of M(s0). A start **converges** when
its last |ds| < 1e-9 within 30 steps (the driver's rule). One log line per start.

## Development run (`dev/`, before the grid)

Starts at offsets (dRe, dIm) from each known zero, 22 lower and 24 upper, all at (50, 451). `dev/dev_table.txt` is the
table (`python indep_ell3_547_dev.py`), the logs are `dev/dev_basin_lo.log` and `dev/dev_basin_up.log` (exit 0 both).
It reads: a start hits when it converges to within 1e-6 of s6.

| zero | along dIm at dRe = 0 | along dRe at dIm = 0 | off-axis, 6 starts (0.002, +-0.004), (0.004, +-0.008), (0.008, +-0.016) |
|---|---|---|---|
| lower | hits dIm = -0.008 to +0.016 and +0.032, misses -0.016, -0.032, +0.064, +0.128 | hits dRe = 0.002 to 0.016 | 6 of 6 hit |
| upper | hits dIm = -0.008 to +0.008 (20 Newton steps at -0.008), misses +-0.016 and further | hits dRe = 0.002 to 0.016 | 4 of 6 hit |

The upper zero's basin is the narrower: its contiguous extent along Im at dRe = 0 is [-0.008, +0.008], width 0.016. The
basin is not convex: the upper zero's starts (dRe, dIm) = (0.004, +0.008) and (0.008, +0.016) miss, while (0.004, -0.008)
and (0.008, -0.016) hit. Converged ends that are not #6's zero were seen from upper starts far in Im: 2.424e-09 + 0.5126371 i
(dIm = +0.032) and 3.054e-08 + 0.3877696 i (dIm = +0.128). Unconverged starts end near Re s = -0.008 to -0.009.

## The declared grid (`indep_ell3_547_grid.py`)

| quantity | value |
|---|---|
| columns, Re s | 0.0025, 0.0075 (centers of two bins of [0, 0.01]) |
| rows, Im s | 0.01375, 0.02125, ..., 0.99625: centers of 132 bins of width 0.0075 of [0.01, 1] |
| starts | 2 x 132 = 264, row by row, left to right |
| planted rows | the four lowest rows (Im 0.01375 to 0.03625), 8 starts |
| K-mutation starts | the four grid starts nearest to each known zero (8 starts, geometry only) |

Sizing. The row step 0.0075 is below the upper zero's measured Im extent 0.016, so any lattice alignment puts at least
floor(0.016 / 0.0075) = 2 rows inside it at dRe = 0. The nearest starts to the lower zero are 0.0042 and 0.0047 away in
Im, and to the upper zero 0.0036 and 0.0056 in distance (|dIm| 0.0025 and 0.0050). The dev run hit at 18 of 18 starts with
|dIm| <= 0.004 and 0 <= dRe <= 0.008 (9 per zero); that is not a proof for the 8 nearest starts, and K and SZ test it. No start lies within 1e-3 of #6's zeros
(`check_far`, asserted by `python indep_ell3_547_grid.py`).

## Definitions

* **Distinct zero.** Single-linkage clusters of the converged end points, radius CLUSTER = 1e-7. Its s is the mean.
* **B_STAB** = 10 x max(S(L = 50), S(L = 60)) over #544's two zeros, from its logs by `Rec544.spread` = 9.768e-09.
* **N rule.** A distinct zero is confirmed by two runs from its mean: at (L, N) = (60, 541) with `true1`, and at
  (50, 451) under `--mutate ell`. It counts as a zero only if |s60 - s| <= B_STAB (stable) and the `ell` run does not
  converge or ends more than MOVE = 1e-4 away (moves). Both are always reported.
* **Confirmation cap.** If there are more than 25 distinct zeros, the 25 with the most starts are confirmed; the others
  show n/a and do not count.
* **In region**: 0 <= Re s <= 0.01 and 0.01 <= Im s <= 1. Every converged zero is reported with its Re s, in or out.

## Checks

Each check can fail. `python indep_ell3_547_record.py --raw ~/Source/negative-mass-raw [--stage P|A|all] [--mutate M]`
prints `CHECK <id> PASS|FAIL`, and exits 1 if any fails. With `--mutate M` the named check must fail (exit 1).
`python indep_ell3_547_record_planted.py` runs the record script on synthetic logs with a known answer (six zeros, two
of them unstable or unmoved, an l = 2 window) and requires 8 expectations and all 8 mutations to behave as written in
that script.

| id | claim | bar | mutation, and the check it must fail |
|---|---|---|---|
| P | the planted l = 2 zero (#501's (50, 451) value) is found through the same code path | >= 2 of the 8 planted starts end within 1e-8 of it, all 8 present, and it passes the N rule | `p_shift` (reference moved 1e-6), `p_ell` (starts run under the `ell` mutation, logs `p/p_l2_ell`): P FAIL |
| GRID | every declared start has exactly one log line, no other | 0 missing, 0 extra | `grid_drop` (one line dropped): GRID FAIL |
| K | both known zeros are found from a start more than 1e-3 away | >= 1 hit within 1e-8 of #544's cell value per zero | `k_shift` (reference moved 1e-6), `k_ell` and `k_qsign` (the 8 K starts under the driver's `--mutate ell` and `qsign`, logs `k/k_ell`, `k/k_qsign`): K FAIL |
| SZ | the sizing holds | >= 2 hits per known zero | not separately mutated; it fails on the same inputs as K (`k_ell`, `k_qsign` give 0 hits) |
| NK | the N rule counts both known zeros (its positive control) | both known zeros stable and moving | `n_L40` (the (40, 361) values of #544 in place of the (60, 541) ones, which differ by more than B_STAB), `n_noell` (no move): NK FAIL |
| N | every other converged zero is reported, with its Re s and the verdict of the N rule | none: a report | `n_L40`, `n_noell` act on the known zeros only, through NK |

A failed check is a result, and no bar is loosened after the data. The statuses are *numerical evidence*.

## Predictions (written before any run of record)

* P passes: the l = 2 zero at Im 0.0191 lies among the planted rows 0.01375 to 0.03625, each within 0.017.
* GRID passes if the compute cap below does not stop the stage; otherwise it fails and the unrun rows are listed.
* K and SZ pass: the 8 starts nearest to the known zeros have |dIm| <= 0.0050 and dRe <= 0.0075, next to the dev starts
  that all hit.
* Other converged ends exist (two were seen in the dev run). Prediction: most do not pass the N rule, because box modes
  move with L as #544's L = 30 point 3.49e-04 + 0.2767 i did. A converged end that is stable and moves under `ell` would
  be a new zero; none is predicted.
* Cost: converged starts 25 to 50 s, unconverged 60 to 170 s, so about 70 s on average.

## Order, load and stops

1. Stage P: the two planted runs, `record --stage P`, then the planted confirmations (`make_jobs.py BP`).
2. Stage K: the two solver-mutated runs.
3. Stage A: 132 row jobs, two workers (`run_stage.sh`), the second started when the 1 minute load is below 4.
4. `record --stage A` writes `data/clusters.json`; the confirmations of stage BA follow (`make_jobs.py BA`); then the
   record, the graph and the note.

At most 2 processes, nice 10, one BLAS thread each, detached `systemd-run --user` units `nm-i547-<name>`. Nothing is
stopped because of memory. **Compute stop**: compute is the sum of the per-start times printed in all logs of this
folder, dev included (2411 s so far). `run_stage.sh` starts no job once it reaches CAP_S = 23400 s (6.5 h) in stage A,
leaving 1.5 h for confirmation; the whole task stops at 8 h = 28800 s (`CAP_S=28800` for BP and BA). Rows not run are
listed as missing and GRID fails.

## Layout

```
I547-rpi5/
  README.md
  dev/       dev_basin_lo.log, dev_basin_up.log, dev_table.txt
  scripts/   run_job.sh, run_stage.sh, make_jobs.py, make_dev_starts.py, jobs_<stage>.txt
  logs/      p/, k/, a/, b/ and exits.txt
  data/      clusters_p.json, clusters.json
  graph/     the search map (SVG) and its script
```

## After the runs (written 2026-12-04; everything above is unchanged)

Code: branch `wip/i547-ell3-search`, commit 257ec69 (the scripts here are copies of it). Every number below is printed by
`./indep_ell3_547_record.sh` (run from `phase2/nonradial`), whose output is `indep_ell3_547_output.txt` on that branch.
Jobs: 123 of 123 exit 0 (`logs/exits.txt`); 29 row jobs (`a/g_row103` to `a/g_row131`) were not started (compute cap).

| id | result |
|---|---|
| P | PASS: the planted l = 2 zero 9.9268e-05 + 0.0190681 i is found from 8 of 8 planted starts and passes the N rule |
| GRID | **FAIL**: 206 of 264 starts run, 58 missing (rows Im 0.78625 to 0.99625) |
| K | PASS: lower zero 14 hits, nearest hit start 0.0042 away; upper zero 11 hits, nearest 0.0036 away |
| SZ | PASS: 14 and 11 hits, each at least 2 |
| NK | PASS: both known zeros are stable (6.4e-11, 5.3e-12 against B_STAB 9.768e-09) and move under `ell` |
| N | report, below |
| mutations | `k_shift`, `k_ell`, `k_qsign`, `p_shift`, `p_ell`, `n_L40`, `n_noell`, `grid_drop` each fail the check named in the table above |

N, the 5 distinct converged zeros other than #6's (Re s as found at (50, 451)):

| id | Re s | Im s | starts | \|s60 - s\| | moves under `ell` | counts as a zero |
|---|---|---|---|---|---|---|
| c03 | +3.053873e-08 | 0.387769600 | 23 | 6.6e-13 | yes (no convergence) | yes |
| c04 | +2.424469e-09 | 0.512637132 | 15 | 1.4e-10 | yes (no convergence) | yes |
| c05 | -7.158970e-08 | 0.635817561 | 15 | 1.8e-07 | yes (no convergence) | no: unstable, Re s < 0 |
| c06 | +9.070978e-08 | 0.635817561 | 9 | 1.8e-07 | yes (no convergence) | no: unstable |
| c07 | -2.255948e-08 | 0.715132304 | 4 | (60, 541) run did not converge | yes (no convergence) | no: unstable, Re s < 0 |

Deviations and observations (reported, not corrected):

* Stage A cost 95 s per start (19634 s for 206 starts) against the 70 s predicted. The 6.5 h cap ended it after row 102
  (Im 0.77875). The cap was not raised and the rows were not run, so GRID fails. Total compute 25103 s (6.97 h) of 28800 s.
* c05 and c06 are 1.6e-07 apart at (50, 451), just beyond CLUSTER, and their (60, 541) runs end 1.1e-10 apart in Re s
  (9.4007e-09 and 9.5138e-09) at Im s 0.6358177. They are probably one zero that scatters at (50, 451). Both are 1.8e-07
  from their (50, 451) value, 18 times B_STAB, so neither counts. CLUSTER and B_STAB are unchanged.
* "Moves under `ell`" holds for c03 to c07 by non-convergence in 30 steps (the rule's first clause), not by displacement:
  c05, c06 and c07 end 8.4e-05, 8.4e-05 and 1.8e-06 from their start, c03 and c04 end 1.1e-02 and 0.17 away. Only c01 converges
  elsewhere (2.3e-02 away). The N rule is unchanged.
* The graph in `graph/` was checked to be well-formed XML with no NaN and no negative sizes; it was not looked at in a
  renderer (no rasterizer on rpi5), and it was not opened (rpi5 is not the coordinator machine).

Layout additions: `scripts/chain.sh`, `scripts/jobs_*.txt`, copies of the `indep_ell3_547*` scripts in `scripts/`, the
graph script and its SVG in `graph/`.
