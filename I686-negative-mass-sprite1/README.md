# I686-negative-mass-sprite1: ensembles of scipy's polar D at (l, γ) = (6, 1000) (and (5, 1000, phi)) on the exact-J system, for A_6 and the exponent to #271's (6, 12000)

Machine: sprite1 (a Fly sprite, 8 logical CPUs, AMD EPYC family 25 with AVX2 and no AVX-512, Linux 6.12, Python 3.14.4, numpy 2.5.4, scipy 1.18.1 in `~/venv`); crate built with `cargo build --release` in `phase2/nonradial/taylor_polar` of the worktree `~/w686`
(negative-mass main at 2d23e6aed1dbab9685cccfaa7208072bd8fddd49 plus the uncommitted `taylor_drift.py` mode `a6-check`, the note section "#686" and the output section).
Crate binary sha256 3543325156b315b9dfdb0d56d6a1ea892d408ab0e2e0bbd61bbbbc5a3c485a65.
Issue: https://github.com/nmoinvaz/negative-mass/issues/686. Ran under `nice -n 10`, `OMP_NUM_THREADS=1`, at most 4 processes.

The design (`DESIGN.md`, saved 2026-12-24 14:21 UTC before the first run at (6, 1000); `DESIGN_1421_original.md` is the first save, amendment A1 is wording only) is the opening part of the note's section in `phase2/nonradial/taylor_drift.md`.
Inputs read, not changed: negative-mass-raw `I271-negative-mass-sprite2` (the (6, 12000) and (5, 1000, 6000) ensembles, `crate_star_steps.jsonl`, `crate_jtable_l6.jsonl`; copied to `inputs/`) and `I196-mac`.

## Files

- `DESIGN.md` (the design as of the last amendment, A4), `DESIGN_1421_original.md` (the first save, 14:21 UTC, before any run at (6, 1000)); `inputs/` (copies of #271's `crate_star_steps.jsonl` and `crate_jtable_l6.jsonl`).
- `jsonl/`: `cplanes_l6_g1000_{base,phi}.json` (the crate's D and planes, once per ensemble), `cplanes_l5_g1000_phi.json`; `floor_l6_g1000_{base,phi}_e0..7.jsonl` (the realizations of record); `floor_l5_g1000_phi_e0..7.jsonl` (S5).
- `repro/`: the controls: `cplanes_l5_g1000_base.json`, `floor_l5_g1000_base_e0..7.jsonl` (C6_REPRO, C6_REPRO8, and the A_5 of RATIO), the regenerated `crate_jtable_l6_regen.jsonl` and `crate_star_steps_regen.jsonl` (C6_J6). `repro_dx/`: the same job (5, 1000, base, e = 0) under `OPENBLAS_CORETYPE` Haswell, Sandybridge, Nehalem and a plain rerun (A2; SkylakeX stopped with an illegal instruction, `logs/dx_sky.log`).
- `s5b/`: (5, 1000, base) e = 8 .. 23 (information); `s12/`: (6, 12000, base) e = 0 .. 7 on this machine with #271's `cplanes_l6_g12000_base.json` (information).
- `logs/`: one log per job and control (`ctl_*`, `dx_*`, `run_*`, `s5b_*`, `s12_*`); `run_jobs.out` has the stage times. `final_none.log`, `final_mut_*.log`: `a6-check` on the data of record and each mutation (every log ends with its `exit=`); `final_checks.sh` the commands; `run_*.sh` the launchers; `assemble_output.py` builds the note's output section from these logs.
- Not here: the stopped first launch of S5b (it wrote to `repro/` by mistake and was stopped by PID before any file existed; its four logs are not kept).

## What is in it (counts)

(6, 1000) base 8, phi 8 (16 of 16, none stopped, 35 .. 51 s each); S5 (5, 1000, phi) 8; the controls (5, 1000, base) 8; S5b 16; S12 8 (about 520 s each). `a6-check` (`final_none.log`): 19 pass, 2 fail (C6_REPRO: kernel-dependent rounding, A2; RATIO for `base`), exit 1;
the 14 mutations (`final_mut_*.log`) each exit 1. Software: Python 3.14, numpy and scipy as in `~/venv` (versions in `logs/versions.txt`), the crate built with `cargo build --release` (sha256 above), AMD EPYC (family 25), `OMP_NUM_THREADS=1`, `nice -n 10`, at most 4 processes.
- `dev_unchanged/`: the original script (`git archive HEAD`) against the edited one on `floor-check` and on `check` (same arguments; both outputs and the empty `diff`s).

Coordinator's note: `inputs/crate_jtable_l6.jsonl` and `repro/crate_jtable_l6_regen.jsonl` are byte-identical to `I271-negative-mass-sprite2/crate_jtable_l6.jsonl` (md5 4878a41b...) and are not kept here; copy that file to both paths to rerun. `mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: `a6-check` and `--mutate=gamma_ratio6`; `repro_mac/`: one realization (5, 1000, base, e = 0) on Accelerate). See `phase2/nonradial/taylor_drift.md`, Coordinator's review (#686).
