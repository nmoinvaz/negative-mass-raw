# I90-rpi5: minimising Natario's E_-/v over the shift profile (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with another project), one process at a time at nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/90
Branch: `wip/i90-natario-profile` (worktree `~/Source/negative-mass-i90`), script `notes/warp/natario_profile.py`.

Holds the logs and the jsonl of the runs of record (`runs/`), the graphs and their script (`graphs/`), and the pilots.
Pilot runs made before the design was committed are listed under "Pilots" below and are not results of record.

## Runs of record (2026-12-19)

Both started at HEAD fdbeaa5 of the branch (natario_profile.py last changed in 7670a0c). Detached, `nice -n 10`,
`OMP_NUM_THREADS=1`. `notes/warp/natario_profile_output.txt` in the repository is these logs with the commands as headers.

| file | command (from the worktree) | result |
|---|---|---|
| runs/controls_driver.txt | `python notes/warp/natario_profile.py --controls` | 15 of 15 lines pass (unmutated run and 14 mutations), exit 0, about 5 min |
| runs/table_all.txt | `python notes/warp/natario_profile.py --part=all --nmax=256 --out=table.jsonl` | 86 checks pass, exit 0, about 38 min |
| runs/table.jsonl | written by the line above, one row per width | L at N = 16 ... 256, gaps, quadrature doubling, widths, tanh L, ramped L, E_-/v, g nodes |
| runs/summary.txt | `python notes/warp/natario_profile.py --part=summary --out=table.jsonl` (run in runs/) | tables 1 to 5; added to the script after the launch, reads the jsonl only |
| runs/code_commit.txt | `git rev-parse --short HEAD` at the launch | fdbeaa5 |

## Graphs

`graphs/graph_natario_profile.py` (run in `graphs/` as `python graph_natario_profile.py ../runs/table.jsonl .`) writes
`natario_profile_minL.svg` (min L and the tanh family against the width, log-log) and `natario_profile_shape.svg` (the
minimiser's -n'/max|n'| against t). `graphs/data_graphs.py` is the vendored drawing module, unchanged. The SVGs were checked
for well-formed XML only: there is no display on this machine, so they have not been opened in a browser.

## Pilots

Before the design was committed (2026-12-19). Scripts and outputs are in `pilots/`. None is a result of record.

| file | what it showed |
|---|---|
| pilot1.py, pilot2.py | C1 quadratic-spline LP for the planted TV problem (dense LP, convergence O(1/K)); abandoned |
| pilot3.py, pilot3b.py, pilot3c.py | C1 quadratic-spline LP on the real objective; HiGHS status 4 at Delta = 1.0, K = 16; abandoned |
| p1.py, t_p1.py | C0 piecewise-linear g: planted TV exact (8, 32) but the real objective overcounts smooth curvature (3.80 against analytic 2.4167); rejected |
| p2.py, geo_p2.py, run_p2.py, scan_p2.py, look_p2.py | C0 piecewise-quadratic g with exact knot-jump costs, geometric mesh with end grading; adopted |
| out_p2_01.txt, out_p2_18.txt | p2 outputs at Delta = 0.1 and 1.8 |

Pilot numbers quoted in notes/warp/natario_profile.md come from these.
