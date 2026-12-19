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
real comparison follows). It is run on each of the nine pairs. A second mutation, `mutate_cmp.sh`, scales one rerun root
by 1 + 1e-4 and flips one `?` flag in a copy of the rerun log, and must fire on both.

## Parallelism

`launch_I56.sh LISTFILE` is a worker. It takes the next job of LISTFILE under a lock and starts it when none of this
task's `scan_canonical|crossing|strongfield` processes run, or when fewer than three run and no process whose directory or
command line names choptuik runs (checked once a minute; the gate is logged in `queue.log`). Nothing is stopped if
choptuik-large-d starts later. Memory is only logged (`memwatch.log`), never a stop reason.

## Files

Filled in as the work goes on; see `queue.log` for start and end times.
