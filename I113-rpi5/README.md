# I113-rpi5: the independent FD spectrum of #10 on a grid mapped to the star's wall

Machine: rpi5 (Raspberry Pi 5, 4 cores, aarch64, 8 GB), at most two processes, `nice -n 10`, `OMP_NUM_THREADS=1`,
`OPENBLAS_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/113

Code: `phase2/radial/` of nmoinvaz/negative-mass on branch `wip/i113-fd-wall` (base main at the start of the task).
Python 3.14 from `negative-mass-venv314`. Run from `phase2/radial/`, with `$R` this folder and `$I10` the folder
`I10-rpi5` of this repository (read in place: `$I10/snap/star_a<α₀>.npz`, `$I10/modes.jsonl`).

## What is checked

#10's `phantom_fd.py` solves the first-order radial system of the phantom star with a dense QZ (`fd_check.fd_eigs`,
box scheme, 4n × 4n pencil) and compares the lowest real σ² with the shooting root. On the old grid
r = r0 + (R − r0)(0.6 s² + 0.4 s) the error is 21 %, 9.6 %, 5.4 % at n = 250, 400, 550 (α₀ = 2.0): the star's wall
(φ₀ from 0.9 to 0.1 of φ_c, width d = r10 − r90 = 5.0 at α₀ = 2.0, 6.9 at 3.0) holds 9 to 18 grid points there, so
the error is the wall's resolution and not the interior's. The new default grid is r_i = C⁻¹(s_i C(R)) with the
density C′ = 1 + A sech²((r − r_half)/d), A = 10, centered where φ₀ = φ_c/2 (see `explore_wall.log` for the wall of
each star). It is analytic, so the box scheme stays second order.

## Acceptance, fixed before the run

| id | criterion | stars |
|---|---|---|
| F1 | unchanged: Richardson with order 2 on the two largest n within 1e-2 of shooting, and the last step smaller than the one before | 1.5, 2.0, 3.0 |
| F2 | unchanged: no real σ² < −1e-8 and no complex σ² with abs < 0.3 and abs(Im) > 1e-7, at the smallest and largest n | 1.5, 2.0, 3.0 |
| F3 | new: the plain FD root at the largest n is within 1e-2 of the shooting root | required 2.0, 3.0; recorded 1.5 |
| F4 | new: the order fitted to the last three n (`judge`, error ∝ n^−p through three values) is in [1.8, 2.2] | 1.5, 2.0, 3.0 |
| M1 | `--mutate=eps` (the source's sign flipped on the same star) fires F1 and F3 | 2.0, 3.0 at n = 250, 400, 550 |
| M2 | `--mutate=oldgrid` (the old grid in the same code path) fires F3 and F4 and gives #10's numbers | 2.0, 3.0 at n = 250, 400, 550 |
| S | `--selftest`: planted sequences (order 2, limit moved 30 %, order 1.4, order 2.6, plain 1.07e-2) fire as expected; the sech² grid is smooth and a top-hat density (a kink) fires the smoothness test; α₀ = 1.5 holds, with `eps` fires | 1.5 |
| B | `fd_check.py`'s default grid is bit-identical to main's and its stored output is unchanged | n = 250 bit-identical; full rerun diffed |

Ladder n = 250, 400, 550, 800, 1100 (pencil 4n: 4400 at the top). The pilot is α₀ = 3.0 at n = 1100 on the
mapped grid, written to the cache that the main run reads, so it is not repeated. If the pilot takes more than 2 h or
fails, the ladder ends at n = 800 and the fitted order uses n = 400, 550, 800. No limit is widened. If F4 is not met,
the order, and the cause, are reported.

Outcome of the pilot (added after it ended): `pilot_a3.0_n1100.log` has only its header. `timeout 7200` ended the process
at 2 h, which also ended `/usr/bin/time`, so `pilot_a3.0_n1100.time` is empty; the pilot's own rss was 876 MB at 64 min
(the process table). The ladder therefore ends at n = 800 (`ladder_to800.*`, `run_B.sh` and `ladder_1.5.*`).

Error bars: the Richardson values are extrapolations of the plain values (a spread over fit choices, not an
enclosure). The plain root is compared with the shooting root of `I10-rpi5/modes.jsonl` (tolerance of that
integration, 1e-9 or better) and with the crate value of #194 (`phantom_fd.CRATE`, 30 digits).

## Files

| file | what |
|---|---|
| `explore_wall.py`, `explore_wall.log` | wall geometry and the old grid's spacing at r_half for the three stars (rerun for this folder) |
| `explore_proto.py`, `explore_rule.py`, `explore_time_fd.py` | the scratch scripts of the grid design (prototype of `wall_grid`, the rule at n = 250, 400, old-solver timing). Their console output of the design session was not saved; the main run reproduces the n = 250, 400 numbers. Run from `phase2/radial/` |
| `bitid.py` | `python bitid.py $I10/snap <main's fd_check.py> 250`: the new and the original `fd_eigs` at α₀ = 1.5, n = 250 are `np.array_equal` |
| `fd_check_rerun.txt`, `.time` | `fd_check.py` rerun on the changed file, diffed with `fd_check_output.txt` |
| `fd_wall.jsonl` | the cache: one line per solve (star, n, grid, mutation, lowest real root, negative and complex lists, seconds, peak rss, grid summary) |
| `pilot_a3.0_n1100.*` | the n = 1100 pilot, ended by its 2 h cap |
| `ladder_to800.*`, `run_B.sh`, `exit_codes.txt` | the ladder n = 250..800 for α₀ = 3.0, 2.0, 1.5 (queue A) and queue B (α₀ = 1.5, the two mutations, the selftest) with the exit code of each step |
| `final.log`, `final.json`, `final.err`, `final.time` | the verdicts and tables for α₀ = 1.5, 2.0, 3.0 at n = 250, 400, 550, 800, assembled from the cache (no solve): `python phantom_fd.py $I10/snap $I10/modes.jsonl $R/final.json --alphas 1.5,2.0,3.0 --ns 250,400,550,800 --cache=$R/fd_wall.jsonl` from `phase2/radial/`; exit 0 |
| `ladder_1.5.*`, `ladder_to800.*` | the solves: queue B's α₀ = 1.5 (exit 0), and queue A's α₀ = 3.0, 2.0 (exit 0; 1.5 came from the cache) |
| `mutate_eps.*`, `mutate_oldgrid.*` | `--mutate=eps` and `--mutate=oldgrid`, α₀ = 2.0, 3.0, n = 250, 400, 550; exit 1 each, as required (they must fail) |
| `selftest.*` | `--selftest --snap $I10/snap`: planted sequences, grid smoothness (and its kinked control), α₀ = 1.5 as it is and with `eps`; exit 0 |
| `exit_codes.txt` | exit code of each step of queue B and of `final` |
| `graph_fd.py`, `data_graphs.py`, `fd_convergence.svg`, `fd_convergence_table.md` | the figure of plain error against n (data from `fd_wall.jsonl`, `I10-rpi5/modes.jsonl` and `I10-rpi5/fd.json`); `data_graphs.py` is the vendored drawing module of the arriba graph-data skill 1.3.5, unchanged |

## Results (code at 8757a4b of `wip/i113-fd-wall`)

| id | result |
|---|---|
| F3 | PASS: plain error at n = 800 is 5.95e-4 (α₀ = 2.0) and 5.65e-4 (3.0); 5.28e-4 at 1.5 (recorded) |
| F4 | PASS: fitted order from n = 400, 550, 800 is 2.002 (1.5), 1.997 (2.0), 2.009 (3.0) |
| F1 | PASS at all three stars: 9.5e-7, 3.5e-7, 1.5e-6 from shooting |
| F2 | PASS at all four n: no negative and no complex σ² below 0.3 |
| M1 | fires: F1 and F3 FAIL at α₀ = 2.0 (49% off) and 3.0 (59% off); selftest star 1.5 (37% off) |
| M2 | fires: F3 and F4 FAIL; α₀ = 2.0 order 1.437, 3.0 order 1.092 (#10: 1.44, 1.09), the plain values equal `I10-rpi5/fd.json`'s |
| S | PASS (exit 0) |
| B | PASS: `np.array_equal` at n = 250; `fd_check.py` rerun diffs empty against `fd_check_output.txt` |

The `rss` columns in `fd_wall.jsonl` and the tables are the peak of the whole process up to that solve, not of the solve.
Timings were taken with two of my processes running, so they are upper bounds for one process alone.
