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

Code `wip/i141-tanh-sizes` 44c3c25 (`run.log` line 1). All nine record runs ran as launched, in the order of `run.log`, with no wait for
memory (available 29 to 30 GB at every start) and no run over its wall limit. choptuik-large-d's load average was 14 to 19 on 20 cores.

| criterion | verdict | numbers |
|---|---|---|
| R1 own sizes unchanged | pass | main's script and the branch's: exit 0 and 0 for planted and for shift, `diff` of the logs shows only the `peak resident memory 0.20 GiB, wall 6 s` / `4 s` line (planted) and `0.55 GiB, wall 164 s` / `149 s` (shift). Lines 29-34 and 35-39 of `notes/warp/tanh_spectrum_output.txt` equal the branch's planted and shift sections, byte for byte |
| R2 planted, P = 200, 160 panels | pass | exit 0. ρ = 1.000000000000. Worst level error 7.1×10⁻¹⁵ (m = ½), 3.6×10⁻¹⁵ (3/2), 2.2×10⁻¹⁵ (5/2), against 1e-10. Top \|μ\| = 1.0000000000, 0.6000000000, 0.4285714286. `real_identity` max \|Re μ\|/\|μ\| 4.1×10⁻¹⁶, 0 real candidates |
| R3 shift, P = 200, 160 panels | pass | exit 0. Worst level error 2.7×10⁻¹⁴ (m = ½), 3.7×10⁻¹⁵ (3/2), 2.5×10⁻¹⁵ (5/2), against 1e-9. ρ = 1.0000000000. max \|Re μ\|/\|μ\| 2.3×10⁻¹⁵ |
| R4 `half` on planted, P = 200 (full sizes, m = ½, 3/2, 5/2) | fires | baseline (R2) exit 0; mutated exit 1, `planted` FAIL: ρ = 2.000000000000, worst error 2.3 (m = ½), 0.93 (3/2), 0.58 (5/2). `real_identity` still passes |
| R4 `lscale` on shift, P = 200 (quick sizes, one sector m = ½) | fires | baseline exit 0, worst error 7.5×10⁻¹¹ (against quick's 1e-5); mutated exit 1, `shift` FAIL: worst error 1.3×10⁻², ρ = 1.0134803759. 1.7×10⁸ times the baseline |
| R5 cost | measured | below |

Cost, from `/usr/bin/time -v` (`Elapsed`, `Maximum resident set size`; the script's own `peak resident memory` equals it to 0.01 GiB in
every run):

| run | exit | wall | peak RSS |
|---|---|---|---|
| `opt_main_planted`, `opt_new_planted` | 0, 0 | 8.1 s, 5.7 s | 0.20 GiB (206,404 kB, 207,352 kB) |
| `opt_main_shift`, `opt_new_shift` | 0, 0 | 2 min 45 s, 2 min 31 s | 0.55 GiB (577,156 kB, 577,696 kB) |
| `planted_p200` | 0 | 1 min 45 s | 0.72 GiB (759,792 kB) |
| `planted_p200_half` | 1 (as designed) | 1 min 44 s | 0.72 GiB |
| `shift_quick_p200` (pilot) | 0 | 5 min 32 s | 2.02 GiB (2,114,532 kB) |
| `shift_quick_p200_lscale` | 1 (as designed) | 5 min 36 s | 2.02 GiB |
| `shift_p200` | 0 | 50 min 12 s | 4.57 GiB (4,790,456 kB) |

The pilot's 332 s projected 11 times, 3650 s; the full run took 3012 s (the p-scaling of the time is about p^2.5 here, not p³). The
memory scaled as p^1.8 for shift (0.55 GiB at p = 60, 4.57 GiB at p = 200) and p^1.1 for planted (0.20 and 0.72), under the p² of the
prediction.

## What the numbers say, and what they do not

- At σR = 8's size P = 200, 160 panels, the planted weight returns ρ = 1 and its levels to 7.1×10⁻¹⁵, and the shifted weight returns the
  same spectrum to 2.7×10⁻¹⁴. Both are about 10⁴ and 4×10⁴ times under the issue's bars. Both mutations fire at P = 200.
- The shift's worst error is smaller at P = 200 than at the own size: 2.7×10⁻¹⁴ against 1.6×10⁻¹¹ (m = ½; the other two m are about 4×10⁻¹⁵
  and 3×10⁻¹⁵ at both). So #96's 1.6×10⁻¹¹ at p = 60 was a radial-resolution error, and P = 200 with 160 panels removes it (p and the panels changed together, so
  which of the two matters is not separated). At quick's angular sizes (dK 14, Lw 16)
  the error is 7.5×10⁻¹¹ at p = 60 and at p = 200 alike, so that one is an angular error.
- These checks show that the code, the Ω basis and the angular coupling are right at P = 200 and 160 panels. They do not show that
  P = 200 resolves the tanh wall (that is `conv`, #96), and they do not cover dK = 28 (the tanh sectors' A has dK = 28; planted uses 12,
  shift 22).
- The σR = 16 size (P = 340, 320 panels) is not run here. Estimate, from this run by scaling (not a measurement): planted about 1 to 2 GiB and
  shift about 12 to 13 GiB (4.57 GiB × (340/200)^1.8 to ^2), shift about 3 to 5 h (3012 s × 1.7^2.5 to 1.7^3). That is under the 28.4 GiB of
  #96's σR = 16 sectors (dK = 28 and 38), because `planted` and `shift` have 26 and 46 channels, not 58 and 78.

## A behavior change to know about

A command that names `--p` or `--npan` and also `planted` or `shift` now runs those two at the sizes. That includes the commands in
#96's logs and in §7's "What ran" table (`--part=vc,planted,shift,tanh --sigmas=8 --p=8:200 --npan=160`): rerun with the branch's script they add
about 1 h 52 min (planted 105 s, shift 3012 s) at σR = 8 and print a `size (...)` line in the two sections. The sectors' arrays and tables do
not change. Without those two options nothing changes (R1).

## Proposed text for §7 of `tanh_spectrum.md` (not applied)

In "The σR = 8 sectors", after "They show that the code and the Ω basis are right at their sizes, not that P = 200 resolves the wall.":

> #141 ran the two checks at σR = 8's size (`--part=planted --sigmas=8 --p=8:200 --npan=160`, and the same with `--part=shift`; dh610,
> one thread, raw `I141-dh610`). `planted` returns ρ = 1.000000000000 with worst level error 7.1×10⁻¹⁵ (m = ½, 3/2, 5/2) and `real_identity`
> 4.1×10⁻¹⁶; `shift` returns the levels to 2.7×10⁻¹⁴. `--mutate=half` (planted, error 2.3) and `--mutate=lscale` (shift, quick sizes,
> m = ½, error 1.3×10⁻²) fail the checks at that size. The σR = 16 size (P = 340, 320 panels) is not run.

and in the acceptance table, the cell "planted and shift checks pass at the sizes used": σR = 8 "pass at P = 200, 160 panels (#141): 7.1×10⁻¹⁵
and 2.7×10⁻¹⁴", σR = 16 "not run at P = 340".

## Amendment 1: `lscale` at full sizes, P = 200, and the σR = 16 size (written before any of these runs)

At the coordinator's request (t2x), after the σR = 8 part above, on the same branch (`wip/i141-tanh-sizes` 44c3c25, no code change) and the same
machine and rules. `run2.sh` and `lib.sh` hold the queue; the logs of `run.sh` are untouched, and a log is never overwritten.

Sizes of the σR = 16 record: `--sigmas=16 --p=16:340 --npan=320`, so p = 340, 320 panels, m = 1/2, 3/2, 5/2, dK = 12 (planted) and 22 (shift),
Lmap = 2, levels n ≤ 4, Lw = 26. The bars are the σR = 8 ones: R2 (planted: ρ = 1 and the worst level error of each m below 1e-10, exit 0,
`real_identity` reported) and R3 (shift: worst level error of each m below 1e-9, ρ = 1 to 1e-9, exit 0).

Rules.
- **One process at a time**: no two `tanh_spectrum.py` solves run together. The memory sampler and the stop watcher below are not solves.
- **Memory**: before each run `free -g` must show at least 20 GB available, else `run2.sh` waits in one loop (`waitmem`, a line every 120 s
  in `run.log`) and the wait is reported on the issue. `mem.log` is a report-only sampler (every 120 s: available GB and the resident size of the
  `tanh_spectrum.py` processes). Nothing stops or kills a process because of memory.

Runs, in this order:

| name | command | what it is |
|---|---|---|
| `shift_p200_lscale` | `--part=shift --sigmas=8 --p=8:200 --npan=160 --mutate=lscale` | `lscale` at P = 200, **full sizes** (dK 22, Lw 26, levels n ≤ 4, tolerance 1e-9), run to the end. The part has no option that restricts m, so this is all three m, a superset of the one sector asked. Baseline `shift_p200` (exit 0, 2.7×10⁻¹⁴) |
| `planted_p340` | `--part=planted --sigmas=16 --p=16:340 --npan=320` | R2 at σR = 16's size |
| `planted_p340_half` | the same with `--mutate=half` | `half` at P = 340, full sizes, all three m, run to the end |
| `shift_p340_lscale1` | `--part=shift --sigmas=16 --p=16:340 --npan=320 --mutate=lscale`, stopped after one sector | `lscale` at P = 340, full sizes, one sector (m = 1/2); also the pilot of `shift_p340` |
| `shift_p340` | `--part=shift --sigmas=16 --p=16:340 --npan=320` | R3 at σR = 16's size |

Verdicts. A mutation fires when the baseline passes and the mutated run fails the target check.
- `shift_p200_lscale` and `planted_p340_half`: exit 1 with `[FAIL] shift` / `[FAIL] planted`. Baselines: `shift_p200` and `planted_p340`.
- `shift_p340_lscale1` (stopped by `run2.sh` with SIGTERM once the line `s = 1.2, a = 0.5 m = 0.5: top ...` is in the log, so no
  `[FAIL]` line and no exit 1): it fires if that line's worst error is above 1e-9 (the check is the maximum over m, so `shift` would fail) while
  `shift_p340` passes. This is weaker than a `[FAIL]` line and is said so in the report. The wall time to that line is the pilot's time.

Stop conditions. `shift_p340` starts only if the pilot reached its first line within 9000 s (the full run is then projected at three times that,
at most 7.5 h), and has a wall limit of 10 h. The other runs have a wall limit of 3 h. A run that hits a limit is a result, reported as it is.

Predictions (expectations, not criteria). `shift_p200_lscale`: `shift` fails with the m = 1/2 error near 1×10⁻² (quick sizes at p = 60 gave
1.3×10⁻², at p = 200 1.3×10⁻²), about 50 min, 4.6 GiB. `planted_p340`: worst errors about 1×10⁻¹⁴, 5 to 10 min, 1 to 2 GiB. `shift_p340`:
errors about 1×10⁻¹⁴ to 1×10⁻¹¹, 3 to 6 h, 12 to 13 GiB (σR = 8's 3012 s and 4.57 GiB scaled by (340/200)^2.5 to ^3 and ^1.8 to ^2; the doubled panels
add to the assembly). The pilot to the first line: 1 to 2 h. These are scalings of one measurement, not measurements.

Not run: σR = 16 `shift_p340` at full m if the pilot is over 9000 s; anything beyond m = 5/2.

### Amendment 1 results, so far (`shift_p340` still running; written 2026-11-29T09:40Z, before its result)

Code 44c3c25 (`run.log`, line `run2 start`). Every start had at least 29 GB available (40, 44, 43, 29, 44 GB), so `waitmem` never waited. `mem.log`
(report only) shows available memory at 18 to 19 GB at three samples (08:55, 08:57, 09:11Z) while `shift_p340_lscale1` held 12.9 GiB: other jobs on the
machine took memory during the run. Nothing was started or stopped because of it, and the rule applies before a start.

| run | exit | what the log shows | wall | peak RSS |
|---|---|---|---|---|
| `shift_p200_lscale` | 1 (as designed) | `[FAIL] shift`: worst error 1.3×10⁻² (m = ½), 1.0×10⁻² (3/2), 8.2×10⁻³ (5/2); ρ = 1.0134803759; max \|Re μ\|/\|μ\| 6.3×10⁻¹⁶ | 29 min 41 s | 4.57 GiB (4,790,744 kB) |
| `planted_p340` | 0 | `[PASS] planted`: ρ = 1.000000000000, worst error 7.7×10⁻¹⁵ (m = ½), 3.7×10⁻¹⁵ (3/2), 2.5×10⁻¹⁵ (5/2); `real_identity` max \|Re μ\|/\|μ\| 4.7×10⁻¹⁶, 0 real candidates | 9 min 21 s | 1.98 GiB (2,077,596 kB) |
| `planted_p340_half` | 1 (as designed) | `[FAIL] planted`: ρ = 2.000000000000, worst error 2.3 (m = ½), 0.93 (3/2), 0.58 (5/2); `real_identity` still passes | 8 min 18 s | 1.98 GiB (2,080,028 kB) |
| `shift_p340_lscale1` | 143 (SIGTERM from `run2.sh`, as designed) | first line only: m = ½, top \|μ\| = 1.0134803759, worst error 1.3×10⁻², max \|Re μ\|/\|μ\| 1.1×10⁻¹⁵ | 1 h 4 min 31 s (first line at 3872 s) | 12.94 GiB (13,564,996 kB) |

- R4 at P = 200 for `lscale` at full sizes: fires. The baseline `shift_p200` passes (2.7×10⁻¹⁴, exit 0), the mutated run fails with 1.3×10⁻², and its
  m = ½ line equals the quick-size run's (1.3×10⁻², ρ = 1.0134803759). That is 4.8×10¹¹ times the baseline.
- R4 at P = 340 for `half` on planted: fires (baseline `planted_p340` exit 0 at 7.7×10⁻¹⁵, mutated exit 1 at 2.3).
- R2 at P = 340: pass, 1.3×10⁵ times under the bar of 1e-10.
- `lscale` at P = 340: the weaker form declared above. The first sector's worst error is 1.3×10⁻², over 1e-9 by 1.3×10⁷; no `[FAIL]` line exists because the
  run was stopped after that sector. The verdict needs `shift_p340`'s baseline to pass.
- Against the predictions: `planted_p340` 1.98 GiB (predicted 1 to 2) and 9 min (5 to 10), errors 7.7×10⁻¹⁵ (about 1×10⁻¹⁴). The pilot's first line came at 1 h 4 min (predicted 1 to 2 h)
  with 12.94 GiB (12 to 13). `shift_p200_lscale` took 29 min 41 s, not about 50: its CPU time was 1642 s user against `shift_p200`'s 2658 s, with the same peak RSS. The
  difference is not explained by these files. Both ran on a machine shared with choptuik-large-d (load average 14 to 19 at `shift_p200`, 12 at the later runs), which may
  be the cause; that was not tested.

### Amendment 1 final result: `shift_p340` (written 2026-11-29T12:40Z)

`shift_p340` ran to the end: start 09:32:51Z with 44 GB available, exit 0, `all checks passed`, wall 2 h 57 min 27 s (10,647 s; `time -v` 2:57:27), peak RSS 12.94 GiB
(13,568,508 kB), user 10,364 s, system 220 s, 99% of one core. `run2.sh` then wrote `run2 done` at 12:30:19Z. No `waitmem` wait happened in the queue.

| m | top \|μ\| | worst error over levels n ≤ 4 | max \|Re μ\|/\|μ\| |
|---|---|---|---|
| 1/2 | 1.0000000000 | 3.1×10⁻¹⁴ | 2.9×10⁻¹⁵ |
| 3/2 | 0.6000000000 | 2.9×10⁻¹⁵ | 3.5×10⁻¹⁵ |
| 5/2 | 0.4285714286 | 3.2×10⁻¹⁵ | 3.5×10⁻¹⁵ |

`[PASS] shift: p = 340, 320 panels: worst error over the levels 3.1e-14, rho = 1.0000000000, max |Re mu|/|mu| 3.5e-15`. The bar is 1e-9.

Verdicts for Amendment 1, against the criteria written above:

| criterion | verdict | numbers |
|---|---|---|
| R3 shift, P = 340, 320 panels | pass | worst error 3.1×10⁻¹⁴, 3.2×10⁴ times under 1e-9; ρ = 1.0000000000 |
| R2 planted, P = 340, 320 panels | pass | ρ = 1.000000000000, worst error 7.7×10⁻¹⁵, 1.3×10⁵ times under 1e-10 |
| R4 `lscale`, P = 200, full sizes | fires | `shift_p200` passes at 2.7×10⁻¹⁴; mutated `[FAIL]` at 1.3×10⁻² (m = ½), exit 1 |
| R4 `lscale`, P = 340, one sector (m = ½) | fires, weaker form | `shift_p340` passes at 3.1×10⁻¹⁴; the stopped run's first line shows 1.3×10⁻² (4.2×10¹¹ times the baseline's m = ½ error), over 1e-9. No `[FAIL]` line and no exit 1, because it was stopped. The two other m were not run with the mutation at this size |
| R4 `half`, P = 340 | fires | `planted_p340` passes; mutated `[FAIL] planted`, ρ = 2.000000000000, exit 1 |

Cost at σR = 16 (`/usr/bin/time -v`):

| run | wall | peak RSS |
|---|---|---|
| `planted_p340`, `planted_p340_half` | 9 min 21 s, 8 min 18 s | 1.98 GiB |
| `shift_p340_lscale1` (to the first line) | 1 h 4 min 31 s | 12.94 GiB |
| `shift_p340` | 2 h 57 min 27 s | 12.94 GiB (13,568,508 kB) |

Against the prediction (scaling of one measurement): shift 3 to 6 h (10,647 s is under the 3 h end), 12 to 13 GiB (12.94), planted 1 to 2 GiB (1.98), errors 1×10⁻¹⁴ to 1×10⁻¹¹
(3.1×10⁻¹⁴ for shift m = ½, the others about 3×10⁻¹⁵). Time went as p^2.2 and memory as p^1.8 from σR = 8's `shift_p200` (3012 s, 4.57 GiB), but the `lscale` run at P = 200 took 1779 s, so
the exponent of time depends on which P = 200 run is the base (1.9 from 1779 s to 10,647 s, 2.2 from 3012 s) and its cause was not tested. The time of the first sector of `shift_p340` was 3872 s in the
pilot; the three sectors took 10,647 s in the full run, so the m = ½ sector is about 36% of the time.

What this shows. At σR = 16's size the planted weight returns ρ = 1 and its levels to 7.7×10⁻¹⁵, and the shifted weight returns the same spectrum to 3.1×10⁻¹⁴, as at σR = 8. Both are
far under the bars, and the mutations fire at both sizes. These are the same statements as for σR = 8 above and carry the same limits: the code, the Ω basis and the
angular coupling are right at these radial sizes (m = ½, 3/2, 5/2); they do not show that P = 340 resolves the tanh wall (`conv`, #96), and they do not cover dK = 28 or 38
(planted uses 12, shift 22). The bullet above, "The σR = 16 size ... is not run here", is superseded by this amendment; its estimates were about right.

Not run: `lscale` at P = 340 for m = 3/2 and 5/2, `half` at P = 340 stopped early (it ran to the end), anything beyond m = 5/2, `conv` and the tanh sectors at dK = 28 and 38.
