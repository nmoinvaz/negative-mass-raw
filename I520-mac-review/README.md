# I520-mac-review: the coordinator's cross-machine recheck of #520's crossing of s1 at alpha_0 1.0125–1.0128

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/520. Data: `I520-rpi5` at 0133f9b0
(read only; a scratch copy is used, since the readers write into the folder). Code: the runner's branch `wip/i520-branch` at 5c0f859,
in a review worktree, unchanged. Script: `rc520.py` in this folder.

## What is shared

Everything but the machine: #6's `polar_solver` determinant, the runner's projected ray D (`compact_polar_branch520_ray2`), its root
finder and winding2's box count. This recheck tests reproduction across machines (arm64 against the Pi's aarch64 build of the same
code), with fresh caches, not the method. The method's own controls (planted P12, the 8 variants of F7, the X1 old-D check at 1.0128,
`misplant`, `reverse`, `cb_off`, `w_off`) are the runner's, and their logs were reread by the reproduction below.

## Reproduction (run before this README; recorded here)

`report` and `kmin` of `refine_track.json` rerun on the Mac: every line equal to the stored logs apart from timings (rc 1, as stored).
`boxcheck --prefix=p_` with `real_track.json`: the PASS lines equal the stored ones (10 of 10). `--prefix=q_` with `refine_track.json`:
the four q_ CB lines equal the stored ones; the stored run read only those four boxes, the other four box jobs of the track were never
run (README part 6).

## Criteria of the recheck (declared by the coordinator before any run of rc520.py, 2026-12-02)

    python3 rc520.py roots                        RC1
    python3 rc520.py roots --mutate=offset        must fail RC1
    python3 rc520.py box --star=1.0128            RC2 (expects count 1)
    python3 rc520.py box --star=1.0125            RC2 (expects count 0)
    python3 rc520.py box --star=1.0125 --mutate=expect1    must fail RC2

- RC1: from the stored root at alpha_0 = 1.0128 and at 1.0125, the projected ray D's root finder on the Mac, with the default variant,
  returns the stored root within 1e-9 in |s|; Re s is positive at 1.0128 and negative at 1.0125. `offset` compares against the stored
  root plus 1e-8 and must fail.
- RC2: the q_ CB box of the runner's command at each of the two stars, with an empty cache directory, counts 1 at 1.0128 and 0 at 1.0125
  and returns its planted zero (planted difference 1). `expect1` expects 1 at 1.0125 and must fail.

## Run record

2026-12-02, the coordinator's Mac, `~/Source/negative-mass/.venv`, OMP_NUM_THREADS=2, nice 10; review worktree at 5c0f859; R520 a
scratch copy of I520-rpi5 at 0133f9b0. Logs: `roots.log`, `roots_offset.log`, `rc2_1.0128.log`, `rc2_1.0125.log`,
`rc2_1.0125_expect1.log`, the box outputs `box_1.0128.log`, `box_1.0125.log`, and the fresh caches `cache_1.0128`, `cache_1.0125` (the
`expect1` run read the cache its plain run wrote). rc520.py was not changed between runs.

| run | result | exit |
|---|---|---|
| RC1 roots | 1.0128: +2.1020344280e-04 + 0.3193148515231i, \|diff\| 1.4e-15, Re s > 0; 1.0125: −5.9659026872e-05 + 0.3227485121941i, \|diff\| 1.3e-16, Re s < 0: pass | 0 |
| RC1 `offset` | fails at both (\|diff\| 1.0e-8) | 1 |
| RC2 1.0128 | count 1, planted difference 1: pass | 0 |
| RC2 1.0125 | count 0, planted difference 1: pass | 0 |
| RC2 1.0125 `expect1` | fails (count 0 against 1) | 1 |

The crossing reproduces on a second machine with fresh caches. Nothing here tests the method itself (see "What is shared").
