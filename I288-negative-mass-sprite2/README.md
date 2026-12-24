# I288-negative-mass-sprite2: taylor_polar's J table from multishoot 10.2.2 (step 1 of #288), runs and logs

Machine: negative-mass-sprite2 (a Fly sprite: x86_64, Intel Xeon 2.40 GHz, 8 cores, Linux 6.12; stage 3 of #192 ran on an aarch64 Mac).
Issue: https://github.com/nmoinvaz/negative-mass/issues/288
Tree: worktree `~/w288` of nmoinvaz/negative-mass main at a0aa8dd, uncommitted edits (the coordinator reviews the diff). Note:
`phase2/nonradial/taylor_polar.md`, section "#288: the table from multishoot 10.2.2" (its "Design" part is the same text as `DESIGN.md` of
the task's output folder, saved 2026-12-24 10:06:42 UTC; the first run of record, B0, started 10:08:02).

Process notes (declared, none changed a bar):
- This README was written after the first runs, not before (AGENTS.md asks for before). The criteria are in DESIGN.md, which predates them.
- `s3_steps.py` here is #192's script with one line changed (`HERE` read from `$TP_NONRADIAL`; the original holds a path on the Mac):
  `s3_steps.diff`. `jhash_compare.py`, `compare_tokens.py`, `run_control.py` and `c4.sh` were written for this task.
- The first C4 control grepped `git+`; `cargo tree` prints a git source as `(https://github.com/...)`, so the control found nothing in the base tree.
  The pattern became `git` (matches both) and both trees were rerun; the new tree has 0 lines either way.
- The extra control run of `drop_lo_in`/`drop_lo_out` against T3 and A2 (`run_control.py`) registered A2 as a target by my own choice; A2 (bar 2.1e-4)
  cannot see a lost low word and did not fire; T3 (bar 1e-20) did. Not a criterion.

Layout:
- `DESIGN.md` is in the task's output folder. `bins/`: the binaries (base_default, base_libtable, base_libplane: a0aa8dd as is; bh_default, bh_libtable: a0aa8dd
  plus the `jtablehash` command; new_default, new_libplane, new_complex: the changed tree).
- B0 (stage 3 reproduced at the base): `B0_s3_steps_base.log`, `s3_steps_out_base/`, `B0_cmp.log`, control `B0_ctl_lib_last4.log`.
- C1 (new binary's step lists): `C1_s3_steps_new.log`, `s3_steps_out_new/`, control `s3_steps_out_new_ctl_last4/`.
- C1b (bits): `C1b_hash_bh_default_bh_libtable_new.log`, controls `C1b_controls_new.log`; `jhash_compare.py`.
- C2, C3 (the checks): `c2/G1.log G2.log G3.log` (the 22 checks in three `--only=` groups), `c2/C3_wide_table.log`, `c2/X_drop_lo_*.log` (extra), `c2/tokens_vs_run44.txt`.
- C4: `C4_cargo_tree.log` (made by `c4.sh`). C5: `C5_hash_new_default_libplane_complex.log`, `build_*.log`.
- P0 (pow2): `p0_pow2_probe_src/`, `p0_pow2.log`.
- `commands.log`: the commands and their exit codes.
- Added after the first list: `C1_final_binary.log` (C1 and C1b on the final binary, `bins/new_default_final`), `run_bin.py` (the checks on a chosen binary),
  `t_table.log` (build times), `c2/D_S2_V4_base_binary.log` (S2 and V4 on the base binary) and `c2/E_S2_order_*.log` (S2 after T1, T2, S1 on both binaries),
  `builds/` (cargo logs; `build_new_default.log` is the build that wrote Cargo.lock, so it ran without `--locked`; every later build used `--locked`).
- The 22 checks ran on `bins/new_default` (the binary before a comment-only edit of `main.rs`); the final binary differs by 24 bytes and C1, C1b were rerun on it.
- `c2/F_final_binary_subset.log`: T1, T2, T3, A2, R1 and the wide_table control on the final binary (`bins/new_default`; the one before the comment edit is `bins/new_default_pre_comment`).

`bins/` (the sprite's x86_64 binaries, 37 MB) is not kept: they are rebuilt from the commits named above; `bins_sha256.txt` holds their sha256.
`mac_review/`: the coordinator's rerun on the Mac (aarch64): builds, `cargo tree`, `s3_steps.py` with six `cmp` and the `lib_last4` control, the default checks but TS in one invocation (`run_checks.sh`, 22 pass), `--mutate=wide_table`, and the tokens against #192's `run_44`. See `phase2/nonradial/taylor_polar.md`, Coordinator's review (#288, step 1).
