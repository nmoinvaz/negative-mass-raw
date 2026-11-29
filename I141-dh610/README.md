# I141-dh610: #96's planted and shift checks of `tanh_spectrum.py` at σR = 8's size, P = 200 and 160 panels (the `--p` and `--npan` option, ρ = 1, the shift levels, the `half` and `lscale` mutations)

Machine: dh610-fedora (x86-64, Intel Core i7-12700 12th Gen, 12 cores / 20 threads, 62 GB, Fedora 45, kernel 7.3.3-300.fc45), shared
with choptuik-large-d (load average 14.5 at the start). One process at a time, one thread (`OMP_NUM_THREADS=1`,
`OPENBLAS_NUM_THREADS=1`), `nice -n 10`, launched detached as the systemd user unit `nm-i141-queue`. Python 3.14.10 (Clang 23.1.3),
numpy 2.5.4, scipy 1.18.1, sympy 1.14.0 (`~/Source/negative-mass-venv314`). numpy's SIMD: baseline X86_V2, found X86_V3 (AVX2, FMA3).
Issue: https://github.com/nmoinvaz/negative-mass/issues/141 (follow-up of https://github.com/nmoinvaz/negative-mass/issues/96).
Worktree `~/Source/negative-mass-i141`, branch `wip/i141-tanh-sizes`: origin/main 87edbcc plus 44c3c25 (the option). Raw clone
`~/Source/negative-mass-raw`. Only the σR = 8 size is run here (P = 200, 160 panels). The σR = 16 size (P = 340, 320 panels, 28.4 GiB per
process) is not run on this machine: choptuik-large-d's processes were OOM-killed here twice (`I298-dh610/posts/02_oom.md`, `05_oom2.md`).

Why. #96's acceptance asks that `planted` and `shift` pass "at the sizes used". They ran at sizes of their own (p = 60, 120 panels), so the
coordinator's review counted those two cells as not met. The tanh sectors ran at P = 200 (σR = 8) with 160 panels, Lmap = 2.

## What the option is

`--part=planted` and `--part=shift` take A's radial size from `--p` (for each σR of `--sigmas`, as the tanh part does) and the panels from
`--npan`, when given. The weights do not depend on σR, so σR only names the size. Everything else stays: dK = 12 (planted) and 22 (shift),
Lmap = 2, m = 1/2, 3/2, 5/2, levels n ≤ 4, Lw = 26, 16 nodes a panel. Without the options nothing changes. A command that gave `--p` or
`--npan` with `planted` or `shift` before (the sector commands of #96's logs) now runs them at those sizes.

## Criteria, written before the first record run

Sizes of the record: `--sigmas=8 --p=8:200 --npan=160`, so p = 200, 160 panels, m = 1/2, 3/2, 5/2.

- **R1, option leaves the own sizes unchanged.** `--part=planted` and `--part=shift` from main's script (87edbcc, copy
  `tanh_spectrum_main_87edbcc.py`) and from the branch script, no options: both exit 0, and `diff` of each pair of logs shows only the last
  line but one, `peak resident memory ... wall ... s`. The branch's sections also equal `notes/warp/tanh_spectrum_output.txt` lines 29-34
  (planted) and 35-39 (shift), which came from dh170 and are not machine-bound at the digits printed.
- **R2, planted at P = 200.** Exit 0. In every m (1/2, 3/2, 5/2): top |μ| = 1, 3/5, 3/7 (printed to 10 digits) and the worst error over the
  levels n ≤ 4 below 1e-10, read from the per-m lines; `planted`'s ρ = 1 to 1e-10 (printed to 12 digits). The script's own tolerance is 1e-9
  (`FULL["ptol"]`), so this bar, from the issue, is stricter and is read from the printed numbers. `real_identity` (max |Re μ|/|μ| < 1e-8,
  0 real candidates) is reported; the issue does not name it.
- **R3, shift at P = 200.** Exit 0. In every m the worst error over the levels n ≤ 4 below 1e-9 (the issue's bar, equal to `FULL["stol"]`),
  and ρ = 1 to 1e-9.
- **R4, mutations fire at P = 200** (a mutation fires when its baseline passes and the mutated run fails the target check, with the same
  command and options):
  - `half` on `planted`, full sizes, all three m (the same command as R2 plus `--mutate=half`): exit 1, `planted` fails. Baseline: R2's run.
  - `lscale` on `shift`, quick sizes at P = 200, 160 panels (`--quick`: m = 1/2 only, dK 14, Lw = 16, levels n ≤ 2, tolerance 1e-5, the
    script's `--controls` configuration): baseline exit 0 and `shift` passes; mutated exit 1 and `shift` fails. This is one sector, m = 1/2,
    at quick's angular sizes but at P = 200 and 160 panels. The full-size shift run (R3) is not repeated with the mutation.
- **R5, cost.** Peak memory and wall of each run, from `/usr/bin/time -v` (`Maximum resident set size`, `Elapsed`), beside the script's
  own `peak resident memory` line.

A failed check is a result, reported as it is: no script is changed and no bar is moved. A bar that is met only by the issue's tolerance and
not the script's is said so.

## Predictions (expectations, not criteria)

From the development runs at P = 60 (`dev/`): planted's worst error 7e-15 at p = 60, 7e-15 at p = 80, so about 1e-14 at p = 200; shift 1.6e-11
(m = 1/2) at p = 60. `half` gives ρ = 2.000000000000 and worst error 2.3 (quick 1.6). `lscale` at quick sizes gives worst error 1.3e-2 and
ρ = 1.0135 against 7.5e-11 unmutated, 1.7e8 times larger. The option is wired: p = 6 and p = 12 make `planted` fail (ρ = 0.998857,
0.999991), p = 60, 80 and 60 panels, 120 and 60 panels do not.

Cost, scaled from p = 60 (planted 6 s, 0.20 GiB; shift 150 s, 0.55 GiB; quick shift 12 s, 0.32 GiB) by p³ in time and p² in memory:
planted about 4 to 10 min and 0.7 GiB; the full shift about 1.5 to 3 h and about 6 GiB (one block of 46 × 200 = 9200 for the shifted weight);
the quick shift about 10 to 25 min.

Pilot and stop conditions (set before launch). The quick shift at P = 200 is the pilot of the full shift. The full shift runs only if the
pilot's wall is at most 1500 s (it then projects about 11 times that, under 4.6 h; 46/30 channels cubed times 3 sectors), and it has a wall limit of
6 h. The other runs have a wall limit of 2 h. Memory is never a stop condition: before each run, `run.sh` waits while available memory is under
16 GB and logs the wait in `run.log`.

## Runs

`run.sh` runs the commands below one after the other from the worktree root (`~/Source/negative-mass-i141`), `nice -n 10`,
`/usr/bin/time -v -o NAME.time`, stdout and stderr in `NAME.log`. `run.log` has the start, `rc` and wall seconds of each. Development
runs at P = 60 and below are in `dev/` (they are not the record). `OLD` is `tanh_spectrum_main_87edbcc.py`, `T` is
`notes/warp/tanh_spectrum.py`.

| name | command |
|---|---|
| `opt_main_planted`, `opt_new_planted` | `OLD --part=planted`, `T --part=planted` |
| `opt_main_shift`, `opt_new_shift` | `OLD --part=shift`, `T --part=shift` |
| `planted_p200` | `T --part=planted --sigmas=8 --p=8:200 --npan=160` |
| `planted_p200_half` | the same with `--mutate=half` |
| `shift_quick_p200` | `T --part=shift --quick --sigmas=8 --p=8:200 --npan=160` |
| `shift_quick_p200_lscale` | the same with `--mutate=lscale` |
| `shift_p200` | `T --part=shift --sigmas=8 --p=8:200 --npan=160` |

## Results

(filled after the runs)
