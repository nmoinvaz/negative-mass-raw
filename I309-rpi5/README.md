# I309-rpi5: walk() of #167's conical walker on multishoot's Walker — this machine's baselines, the comparisons, mutations

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, aarch64, shared with the #330 runner). Issue:
https://github.com/nmoinvaz/negative-mass/issues/309

Written before the first build or run. Amendments, if any, are listed at the end with their reason; nothing above them is
edited. The design and the pass rule of each comparison are the section "walk() on the Walker (#309)" of the crate's
README (`notes/warp/conical_global/README.md`), committed and posted on the issue before `walk.rs` changes.

## Where

| what | where |
|---|---|
| worktree | `~/Source/negative-mass-i309`, branch `wip/i309-walk-walker`, from origin/main f402220 |
| build dirs | `~/Source/negative-mass-i309-target/<arm>`; `off`, `on` = origin/main with `walk.rs` unchanged |
| raw | this folder; `<job>.log` and `<job>.rc` of each job, `arm_<job>.sha256` the binaries it ran |
| toolchain | rustc 1.100.1 (20ddd0171 2026-11-25), cargo 1.100.1 (3acc79c0c 2026-11-05); no rust-toolchain file, the crate states `rust-version = "1.89"`; `--release --locked`, opt-level 3 |
| libraries | multishoot 5.0.0, multisolver 0.3.0, multidouble 6.1.0 (the crate's pins, unchanged) |
| python | 3.14.10, `~/Source/negative-mass-venv314/bin/python` |
| budget | one process at a time, builds `-j 2`, `nice -n 10`, `OMP_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`, `CPUQuota=100%` |
| launch | `systemd-run --user --unit=nm-i309-<name> -p CPUQuota=100% ... sys/run_queue.sh jobs_<N>.txt` |
| job limit | 3 h, then exit 124 |

The committed scripts set `RAYON_NUM_THREADS=2` for their own subprocesses and call `os.nice(10)`, so their jobs run at
nice 19 here, inside the same one-core quota.

## Two arms, three kinds of reference

`off` is the default build, `on` is `--features=locate_lib`. A job name is `<stage>_<arm>_<what>`.

| what | command (from the worktree) | holds |
|---|---|---|
| walkdump | `sys/walkdump` (public `walk()` on fixed cases) | every step's x, state (hi, lo), n_rel, estimate and the outcome, bit for bit, as one hash per walk |
| bin | `sys/bin_outputs.sh` | stdout of `conical_global scan`, `forward`, `plant`, `series`, byte for byte |
| global | `conical_global.py --nobuild --logdir=` | 17 checks and its controls |
| loglog | `conical_loglog.py --nobuild --logdir=` | 20 checks and its controls |
| offgrid | `conical_offgrid.py --grid=ctl --no-controls --nobuild --dump=` | `regress167`, the check that compares the hp walker's verdicts with `walk.rs`'s on #167's 187 points |

The issue says "`regress167` passes 17 of 17 ... at (±2, ±3000)". `regress167` is one check of `conical_offgrid.py`
over 187 points; 17 of 17 is the check count of `conical_global.py`. Both are held: the two rows `global` and
`offgrid` above.

The comparator for script logs and dumps is #216's (`sys/compare_run.py`, `sys/compare_outputs.py`,
`sys/compare_ctl_dirs.sh`), copied unchanged from `I216-mac/sys/`; `compare_outputs.py` has sha256
341f60b737719ab2366664e5299b3dfc84d99a0ee7c2e5b68e98f4b584c0fa6f.

## Amendments

1. (2026-12-25) `walkfull` jobs (`jobs_1b.txt`, run beside the queue; also appended to `jobs_1.txt`): every step's x of every walk (`walkdump --full`, reduced by
   `sys/reduce_full.py` to `walkfull_base_<arm>.txt.gz`). Reason: the mutations' effects are computed from the steps
   before they are declared (`sys/predict.py <arm>` -> `predict_<arm>.txt`). Both are built on the unchanged `walk.rs`.
2. (2026-12-25) Look-ahead for the design, throwaway copies of `walk()` outside the crate. `sys/proto` (the 187 inward
   walks; `proto_off.log`, `proto_on_*`) and `sys/proto_all` (all 442; `sys/proto_all.sh` -> `proto_all_*`, the summary in
   `proto_all_summary.txt`; `proto_all_walkrs.*` is the baseline `walkdump` re-timed in the same window). Reason: a
   plain move to the Walker changes 22 walks, which the design has to deal with before `walk.rs` changes. The baselines
   unit was frozen while they ran.

## Results: baselines

Crate at f402220 with `src/` unchanged. Every job of an arm ran the same three binaries (`arm_<job>.sha256`,
`binaries.sha256`). All finished before any change to `walk.rs`.

| job | exit | result | wall (h:mm:ss) |
|---|---|---|---|
| `base_off_global` | 0 | 17 of 17, 13 of 13 controls fired on target | 0:37:50 |
| `base_on_global` | 1 | 16 of 17 (`scan`: 2 `NONFINITE`), 13 of 13 controls | 1:25:03 |
| `base_off_loglog` | 0 | 20 of 20, 17 of 17 controls | 0:20:31 |
| `base_on_loglog` | 1 | 19 of 20 (`basin`), 17 of 17 controls | 0:41:53 |
| `base_off_offgrid` | 0 | 16 of 16 | 0:02:48 |
| `base_on_offgrid` | 1 | 15 of 16 (`regress167` at (2, 3000) and (-2, -3000)) | 0:16:32 |
| `base_<arm>_bin`, `_walkdump`, `_walkfull` | 0 | outputs stored | |

The three feature-on failures are in unchanged code. Their counts equal #207's feature-on runs on the Mac (crate README,
"Comparison"). They are the references for the `on` arm.

## The 22 walks (`cause.log`, `sys/cause`)

`sys/cause` is the baseline `walk.rs` with a print at each `NonFinite` exit (`walk.diff`), run on the 22 walks that
differ under the plain move. All 22 repeat the baseline's step count and last x. Build and run, from `sys/cause`:
`cargo build --release` into its own target dir, then the binary with no argument.

| walks | exit | what the print shows |
|---|---|---|
| 18 `forward`, `flip_side` b and c | planned step 0 | kt = 30, tol = 1e-32, largest order-30 coefficient 4e291 to 9e291: `tol / e` underflows to 0 |
| `flip_side` a, `n-drift` a | coefficient not finite | order 30, field F'', NaN; the orders below are finite (1e260 to 1e273) |

The NaN is read as an overflow inside the x-unit recursion. The operation was not traced.

## Results: comparisons

All jobs finished. `compare_summary.md` has one row per job: exit codes, check counts, the comparison and the CPU time.
`python3 -I sys/summarize.py` rewrites it and `cmp_new_*.txt`, and exits 1 if a feature-off comparison differs beyond
the two planted walks. It exits 0. The conclusions and their status words are in the crate README.

| files | what |
|---|---|
| `new_<arm>_<job>.log`, `.rc`, `ctl_new_*`, `bin_new_*`, `dump_new_*` | the runs of 5638eb1 |
| `cmp_new_on_global_aligned.txt` | `python3 sys/align_logs.py base_on_global.log new_on_global.log`: the same two logs with their lines aligned, 11 blocks |
| `mut_*`, `cmp_mut_off_tiny_walkdump.txt` | the mutations |
| `bin_final_off/`, `bin_final_off.log`, `build_final_off.log` | feature-off binaries of c653f3f (comment-only commits after the runs); `SHA256` equal to `bin_base_off`'s |
| `clippy_{base,branch}_{off,on}*.log` | `bash sys/clippy.sh <worktree> <scratch dir>`; `base` is f402220; `_allow` allows `needless_range_loop`, `_list` drops `-D warnings` |
| `merged_build.log` | the branch merged into origin/main 455fc19 (which has #204's `offgrid` changes) builds with both features; no check was rerun on the merge |
| `cost.svg` | `python3 -I sys/graph_cost.py`, from `compare_summary.md`, the job logs' load lines and the `n-drift` control logs |
