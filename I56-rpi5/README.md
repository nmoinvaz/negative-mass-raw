# I56-rpi5: root-grid recheck of scan_canonical.py, crossing.py and strongfield.py at 5x and 10x points

Machine: rpi5 (rpi5-ubuntu, Raspberry Pi 5, 4 cores, 8 GB, aarch64, shared with choptuik-large-d).
Issue: https://github.com/nmoinvaz/negative-mass/issues/56
Code: negative-mass checkout `~/Source/negative-mass-i56`, branch `wip/i56-root-grids`, from origin/main 300e5aa (it holds
the coordinator's prep 2418244). Scripts are run from `phase2/radial`. The task writes no method code and does not change
`cmp_scans.py` or its thresholds.

Python 3.14.10, numpy 2.5.4, scipy 1.18.1 (`~/Source/negative-mass-venv314`). Every job runs `nice -n 10` with
`OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=1`, detached (`setsid nohup`). Up to 3 processes at once while no
choptuik-large-d process runs, otherwise 1 (checked before each start by `launch_I56.sh`, see "Parallelism").

## Why

`radial_modes.lowest_modes` brackets roots by sign changes of D(sigma^2) on a fixed grid, so a pair of roots between two
grid points is lost. #9 found the 16 + 16 grid of `lowscan.py` missed the lowest root in 2 of 14 rows. The three scripts
here were never rechecked. Each stored table is rerun with 5x the grid points and compared row by row; any row that
differs is rerun again at 10x.

## What runs

R is this folder. `nneg` + `npos` are the two root-grid sizes of `radial_modes.lowest_modes`.

| stored | grid now | 5x rerun (from `phase2/radial`) |
|---|---|---|
| `scan_eps+1.json` | 16 + 16 | `scan_canonical.py 1 --nneg=80 --npos=80 --out=$R/scan_eps+1_5x.json > $R/scan_eps+1_5x.log` |
| `scan_eps-1.json` | 16 + 16 | `scan_canonical.py -1 0.75,0.7603,0.8,0.85,0.9,0.92,0.925,0.93,0.935,0.94,0.95,0.96 --nneg=80 --npos=80 --out=$R/scan_eps-1_5x.json > $R/scan_eps-1_5x.log` |
| `fine_p.txt` | 16 + 16 | `scan_canonical.py 1 0.92,0.9225,0.925,0.9275,0.93,0.9325 --nneg=80 --npos=80 --out=$R/fine_p_5x.json > $R/fine_p_5x.log` |
| `fine_m.txt` | 16 + 16 | `scan_canonical.py -1 0.925,0.9275,0.93,0.9325,0.935 --nneg=80 --npos=80 --out=$R/fine_m_5x.json > $R/fine_m_5x.log` |
| `crossing_p.txt` | 8 + 8 | `crossing.py 1 --nneg=40 --npos=40 --out=$R/crossing_eps+1_5x.json > $R/crossing_p_5x.log` |
| `crossing_m.txt` | 8 + 8 | `crossing.py -1 --nneg=40 --npos=40 --out=$R/crossing_eps-1_5x.json > $R/crossing_m_5x.log` |
| `strong_p.txt` | 24 + 40 | `strongfield.py 1 0.9,0.8,0.7,0.6,0.5,0.4,0.35,0.3,0.28,0.27,0.26 --nneg=120 --npos=200 --out=$R/strong_p_5x.json > $R/strong_p_5x.log` |
| `strong_m.txt` | 24 + 40 | `strongfield.py -1 1.1,1.15,1.17,1.2,1.25,1.3,1.4,1.5 --nneg=120 --npos=200 --out=$R/strong_m_5x.json > $R/strong_m_5x.log` |
| `strong_p_turn.txt` | 24 + 40 | `strongfield.py 1 0.28,0.279,...,0.262 (19 targets, step 0.001) --nneg=120 --npos=200 --out=$R/strong_p_turn_5x.json > $R/strong_p_turn_5x.log` |

The two scan json tables are compared json against json; the other seven stored tables are `.txt` logs compared with the
rerun's log. The omega and alpha_c lists are the stored rows' (the issue's commands).
Each command also writes stderr to `<name>.err`, and its exit status goes to `done/<name>.rc`.

Pilot (the hardest case, 10x): `/usr/bin/time -v strongfield.py 1 0.26 --nneg=240 --npos=400 --out=$R/pilot_10x.json`.
On the Mac (coordinator): 590 s, row equal to `strong_p.txt`'s (sigma^2 = -2.3625e-05, 1.5127e-03). Stop condition:
the projected 5x total over 24 h at the parallelism available; then post the projection and stop for the coordinator.

A row that differs is rerun at 10x (`--nneg`, `--npos` doubled again, 160 + 160, 80 + 80 or 240 + 400), that row's omega
or alpha_c alone, and the three values (stored, 5x, 10x) are compared. `crossing.py` takes no omega list, so a differing
crossing row is rerun as the whole 17-row command at 80 + 80.

## Comparison rule (`cmp_scans.py STORED RERUN [--rtol=2e-5] [--selftest]`)

Rows are matched by key: (eps, omega) for `scan_canonical.py` logs and json, (eps, alpha_c) for `strongfield.py` logs,
omega alone for `crossing.py` logs (lowest root only). A row agrees when
- both list the same number of roots,
- with the same `?` flags (json: `ok` false), and
- each root is within max(rtol |x|, one rounding step of the printed digits), rtol 2e-5 (`cmp_lowscan.py`'s rule).

A disagreement is a row where any of these fails, or a row present in only one file. The comparer exits 1 on any
disagreement. A row where the lowest root changes sign is listed separately (it can occur with or without a
disagreement). For `crossing.py` logs the fitted zeros of dM/dw, dN/dw and sigma^2 are printed for both files, and
"the crossings move" means those fitted zeros differ between the stored and the rerun table beyond their printed digits.
An error bar here is a spread between two root-grid densities of the same code, nothing more: both runs share every line
of the solver, so agreement shows that no pair of roots hides between the stored grid points, not that D is right.

`--selftest` drops the lowest root of RERUN's first row that has one and must fire (exit 0 only if it does, and then the
real comparison follows). It is run on each of the nine pairs. A second mutation, `mutate_cmp.py`, scales one rerun root
by 1 + 1e-4 and flips one `?` flag in a copy of the rerun, and must fire on both (the flag flip is skipped for
`crossing.py` logs, which carry no flag).

## Parallelism

`launch_I56.sh LISTFILE` is a worker. It takes the next job of LISTFILE under a lock and starts it when none of this
task's `scan_canonical|crossing|strongfield` processes run, or when fewer than three run and no process whose directory or
command line names choptuik runs (checked once a minute; the gate is logged in `queue.log`). Nothing is stopped if
choptuik-large-d starts later. Memory is only logged (`memwatch.log`), never a stop reason.

## Results (2026-12-18, all nine 5x commands rc 0, empty `.err` files)

Every comparison exits 0: every row of every table agrees with its stored row, no row needed a 10x rerun, and the lowest
root changes sign in no row. A "root difference" is |stored - rerun| / |rerun| over the roots of rows with equal root
counts (`maxdiff.py`, `maxdiff_5x_*.log`).

| table | grid stored -> 5x | rows | roots compared | rows that differ | lowest-root sign changes | max root difference | wall |
|---|---|---|---|---|---|---|---|
| `scan_eps+1.json` | 16 + 16 -> 80 + 80 | 13 | 9 | 0 | 0 | 3.44e-11 rel (4.2e-14 abs) | 23 min 57 s |
| `scan_eps-1.json` | 16 + 16 -> 80 + 80 | 12 | 7 | 0 | 0 | 8.50e-11 rel (9.2e-14 abs) | 22 min 36 s |
| `fine_p.txt` | 16 + 16 -> 80 + 80 | 6 | 6 | 0 | 0 | 0 (same printed digits) | 11 min 27 s |
| `fine_m.txt` | 16 + 16 -> 80 + 80 | 5 | 5 | 0 | 0 | 0 | 9 min 26 s |
| `crossing_p.txt` | 8 + 8 -> 40 + 40 | 17 | 17 | 0 | 0 | 0 | 16 min 57 s |
| `crossing_m.txt` | 8 + 8 -> 40 + 40 | 17 | 17 | 0 | 0 | 0 | 16 min 24 s |
| `strong_p.txt` | 24 + 40 -> 120 + 200 | 11 | 21 | 0 | 0 | 0 | 1 h 42 min |
| `strong_m.txt` | 24 + 40 -> 120 + 200 | 8 | 15 | 0 | 0 | 0 | 44 min |
| `strong_p_turn.txt` | 24 + 40 -> 120 + 200 | 19 | 38 | 0 | 0 | 0 | 3 h 46 min |

The crossings do not move: the fitted zeros of dM/dw, dN/dw and sigma^2 are the same to the printed digits in stored and
rerun (eps = +1: 0.92584446, 0.92584446, 0.92584444; eps = -1: 0.92890838, 0.92890838, 0.92890846;
`cmp_crossing_p_5x.log`, `cmp_crossing_m_5x.log`). In `strong_p_turn` the lowest sigma^2 crosses zero along alpha_c between
0.2710 (+1.6831e-07) and 0.2700 (-2.0145e-06) in the stored table and in the rerun alike (a feature of the table, not a
change between the two). The 16 roots of the two json tables are not bit-equal to the stored ones (a denser grid changes the
bracket brentq starts from), but differ by at most 9.2e-14 absolute, below its xtol of 1e-13. The roots of the seven
`.txt` tables carry the same printed digits.

Controls (each could fail and did):
- `cmp_scans.py --selftest` dropped a root from the rerun and fired on all nine pairs and on the pilot pair
  (`cmp_*_5x.log`, `cmp_pilot_10x.log`).
- `mutate_cmp.py` scaled one rerun root by 1 + 1e-4 (the comparer returned 1 on all nine pairs) and flipped one `?` flag
  (returned 1 on the seven tables whose rows carry a flag; `crossing.py` rows carry none, so the script skips it there)
  (`mutate_*_5x.log`, copies in `mutate_5x/`).
- Each stored table against itself passes with the self-test firing (`selftest_stored.log`).
- The choptuik gate was tested with a fake process before the run; `queue.log` shows no choptuik process at any job start.

Cost: pilot 23 min 40 s (rpi5, one thread, row equal to the stored one). The nine 5x commands took 7 h 52 min of one-thread
time in total, 4 h 10 min from the pilot's start to the last job's end on up to three processes (projection: about 9 h
and 4 h, `projection.txt`). The 1-minute load peaked at 3.62 and the 15-minute load at 3.05; the memory log (`memwatch.log`, which only reports) shows at
least 5.3 GB available and at most 584 MB for one process.

## Files

| file | holds |
|---|---|
| `jobs.txt`, `stage1.txt`, `stage2*.txt`, `qpos.*`, `launch_I56.sh`, `launcher_*.out` | job lines, the gated worker, and its output |
| `queue.log` | start and end of every job, with the gate's load and process counts |
| `done/<name>.rc` | exit status of each of the ten commands (pilot and nine 5x) |
| `<name>_5x.log`, `.json`, `.err` | the nine reruns: logs and json (`crossing` json are `crossing_eps+-1_5x.json`) |
| `pilot_10x.log`, `.json`, `.time`, `.err`, `pilot_stored_row.txt`, `cmp_pilot_10x.log` | the pilot, its `/usr/bin/time -v` output and its comparison |
| `projection.txt` | the cost projection |
| `cmp_<table>_5x.log` | `cmp_scans.py --selftest` output per table, exit code on the last line |
| `compare_all.sh`, `compare_all_5x_run*.out` | the comparison driver and its three runs (the first six tables, then eight, then nine) |
| `mutate_cmp.py`, `mutate_<table>_5x.log`, `mutate_5x/` | the value-scale and flag-flip controls and their mutated copies |
| `maxdiff.py`, `maxdiff_5x_first6.log`, `maxdiff_5x_strong_*.log` | largest root differences |
| `selftest_stored.log` | each stored table against itself |
| `memwatch.sh`, `memwatch.log` | the memory reporter (stopped by its exact PID at the end) |
| `gate.lock`, `queue.lock` | empty lock files of the launcher |

No 10x rerun was needed, so there are no `*_10x` files besides the pilot.
