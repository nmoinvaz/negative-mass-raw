# I307-dh170: the lane states and the library's readings at #207's ten pair records, and the independent complex-plane reader's runs

Machine: dh170-fedora (Fedora, x86_64, 8 cores, shared with other projects; load average 4 to 5 at the start). Issue: https://github.com/nmoinvaz/negative-mass/issues/307

Code: worktree `~/Source/negative-mass-i307`, branch `wip/i307-pair-check` from main 5423e35, crate `notes/warp/conical_global/`
(multishoot =5.0.0, multisolver =0.3.0, multidouble =6.1.0, rustc 1.100.0). The design is the opening section of
`notes/warp/pair_check.md`; nothing below the heading "Runs of record" exists before that section is committed and posted.

## trace/ (the lane states and the library's readings, exploratory, written before the design)

`trace/runall.sh` is one traced `offgrid scan` per point, the main arm of I207-mac `run_07` (`--prec dd --mode conserve`, no `--lk`,
no `--rstop`, except `--rstop 1e-8 --rabs 1` at (+-2, +-3000)), plus (1.5, 1e4) in dd and qd. The binary is the crate built with
`--features=locate_lib` and two print statements, which `trace/trace_print.diff` shows (diff of the crate's `src/` against the patched
copy; `Cargo.toml` and `Cargo.lock` are unchanged). The patch is outside the repository (a scratch build, as #207's temporary print).
It prints, at every step at which the library is called (the gate of `loc.rs`), a `STATE` line (the lane's F, F', F'' as the exact
parts of the double-double or quad-double, and x as its bits) and one `LOC` line per field (the library's kind, model, Re, Im,
alpha in the series' scaled variable; x units = value x rho x l). The walk's steps do not depend on the locator, so the traced walks
are the I207 records; `trace/out/*.json` hold the scan outputs and `runall.log` the exits (all 0) and wall times.

`trace/tools/` holds the exploratory readers of the `LOC` lines (`libref*.py`, `summ.py`). The reader of record is
`pair_check.py`, which parses `trace/out/*.err` itself.

| file | point |
|---|---|
| `p2_1e4`, `m2_1e4` | (2, 1e4), (-2, -1e4) |
| `p4_3e4`, `p8_1e5`, `p128_m1e6` | the other TINYSTEP records |
| `p5_3e4`, `p12_1e5`, `p24_3e5`, `p64_1e6`, `p128_m3e6` | the `F->0` records |
| `p2_3000`, `m2_m3000` | (2, 3000), (-2, -3000) |
| `p1.5_1e4_dd`, `p1.5_1e4_qd` | (1.5, 1e4), both lanes |

## Runs of record

From `pair_check.py` at sha256 236bd3c7f098 (commit 421ab9a of `wip/i307-pair-check`, the script unchanged at 9ea1759). `record/` holds the
stages, run in this order, each with its output and, where `--dump` was given, its JSON.

| stage | command (after `pc.sh`, the uv line of the note's Commands) | output |
|---|---|---|
| 1 plants | `--points=none --no-controls --jobs=2` | `record/stage1_plants.txt`, `record/stage1_plants/` |
| 2 controls | `--controls-only --jobs=2` | `record/stage2_controls.txt` |
| 3 pilot, (1.5, 1e4) both lanes | `--points=p1.5_1e4_dd,p1.5_1e4_qd --plants=none --no-controls --jobs=2` | `record/stage3_pilot.txt`, `record/stage3_pilot/` |
| 4 full invocation (plants, 14 points with scans, 13 controls) | the note's Commands, as written | `record/full/pair_check_output.txt`, `record/full/pair_check.json` |

The full invocation's numbers are the ones the note quotes (`notes/warp/pair_check_output.txt` is the same file). Stages 1 to 3 repeat parts of
it and give the same values. `pair_check.svg` (in the repository) was redrawn from `record/full/pair_check.json` by commit e1e0acb, which changes
the graph function only.
