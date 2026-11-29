# I144-dh610: #140's window re-tabulation rerun on an x86-64 machine (the csv against rpi5's and the Mac's, `abscut`, `--part=window`)

Machine: dh610-fedora (x86-64, Intel Core i7-12700 12th Gen, 12 cores / 20 threads, 62 GB, Fedora, kernel 7.3.3-300.fc45), shared
with choptuik-large-d (load average 23 at the start). One process, one thread (`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`),
`nice -n 10`, launched detached as `systemd-run --user --unit=nm-i144`.
Python 3.14.10 (Clang 23.1.3), numpy 2.5.4, scipy 1.18.1 (`~/Source/negative-mass-venv314`).
numpy's SIMD: baseline X86_V2, found X86_V3 (AVX2, FMA3); not found X86_V4, AVX512_ICL, AVX512_SPR (`numpy.show_runtime()`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/144 (rerun of https://github.com/nmoinvaz/negative-mass/issues/140)
Worktree `~/Source/negative-mass-i144`, detached at origin/main 294038e (contains #140's b20b79a; `notes/warp/tanh_spectrum.py` last
changed by 5cdf71a). Raw clone `~/Source/negative-mass-raw`. Code run: `I140-rpi5/retab.py` and `notes/warp/tanh_spectrum.py`,
unchanged. Nothing is recomputed from a solve; every run reads the stored arrays (`I96-win/eig`, `I96-dh610/eig`, `I75-dh170`).

Why. #140's csv is identical on rpi5 (aarch64 Linux) and the Mac (arm64 macOS), both arm64 numpy builds. #96's original logs came
from x86-64 machines, whose `np.abs` may round differently. This is the third machine and the first x86-64 one.

## Criteria, from the issue and the task, written before the first run

- R1. `retab_dh610.csv` equals `I140-rpi5/retab_rpi5.csv` byte for byte (`cmp`), and `I140-mac/rerun/retab_mac.csv` byte for byte.
- R2. `retab.py` exits 0 and its A3 (window = count by position = count by exact modulus, tie group 2, in 22 of 22) and A4 (margin
  >= 1e-13 in every sector) pass, read from the log. (A5 and the planted P1, P2 are reported too.)
- R3. `retab.py --mutate=abscut` exits 1, with A3 failing in at least one sector; the sectors are listed against rpi5's six
  (σR = 8, m = 13/2, 17/2; σR = 16, m = 1/2, 7/2, 11/2, 15/2) and the Mac's seven.
- R4. `tanh_spectrum.py --part=window` exits 0 (`window_planted`, `window_scalar` pass); with `--mutate=abscut` it exits 1 and
  `window_scalar` fails.

A failed check is a result, reported as it is; no script is changed, no threshold moved. If the csv differs, `diff` goes to
`diff_*.txt`.

Prediction (an expectation, not a criterion). The csv holds only machine-independent columns, and the margins are >= 1.9e-12
relative, so no count rests on the last bit of any modulus routine: the csv should match. The sectors where `abscut` fires depend
on the sign of `np.abs(array) - abs(scalar)` at each cut on this machine, which a different libm/SIMD path may change, so the set
may differ from rpi5's six and the Mac's seven (the stored sign column is in `retab_dh610.log`).

## Runs

`run.sh` runs the four commands one after the other and logs each rc and wall seconds to `run.log`. Each stdout+stderr goes to
`<name>.log`. A log is never overwritten; a rerun gets a new number.

| name | command (from the worktree root) | rc | wall |
|---|---|---|---|
| `retab_dh610` | `python -X utf8 ../negative-mass-raw/I140-rpi5/retab.py --tag=dh610 --ts=notes/warp --csv=retab_dh610.csv` | 0 | 3 s |
| `retab_dh610_abscut` | the same with `--mutate=abscut --csv=retab_dh610_abscut.csv` | 1 (A3, σR = 8 and 16) | 2 s |
| `window` | `python -X utf8 notes/warp/tanh_spectrum.py --part=window` | 0 | 2 s |
| `window_abscut` | the same with `--mutate=abscut` | 1 (`window_scalar`) | 1 s |

(`run.log` has the rc and seconds as run; paths in the table are shortened. `--ts` and `--csv` were absolute paths.) The window part
prints a peak resident memory of 0.11 GiB. Free memory was 36 GB before the start; nothing came near a limit.

## Results

| criterion | verdict | numbers |
|---|---|---|
| R1 csv equals rpi5's | pass | `cmp retab_dh610.csv ../I140-rpi5/retab_rpi5.csv` rc 0 (no output) |
| R1 csv equals the Mac's | pass | `cmp retab_dh610.csv ../I140-mac/rerun/retab_mac.csv` rc 0 (no output) |
| R2 A3 | pass | window = position = exact modulus in 11 of 11 at σR = 8 and 11 of 11 at σR = 16, tie group 2 in 22 of 22 |
| R2 A4 | pass | smallest margin 2.2e-11 (σR = 8) and 1.9e-12 (σR = 16, m = 5/2), limit 1e-13 |
| R2 A5, planted P1, P2 | pass | A5: leading \|μ\|v_c differ by 9.1e-11 (A) and 1.4e-9 (B), as on rpi5; P1 and P2 pass |
| R2 totals | as §7 | σR = 8 A 262, B 284; σR = 16 A 194, B 216; A6: no row of §7's tables differs; the supplement gives 654 / 676 and 406 / 424 |
| R3 `abscut` fails A3 | pass, 7 sectors | σR = 8: m = 3/2, 15/2, 17/2; σR = 16: m = 1/2, 7/2, 11/2, 15/2; window 2 below position in each |
| R4 `--part=window` | pass | exit 0; `window_planted` and `window_scalar` pass |
| R4 `--part=window --mutate=abscut` | pass | exit 1; `window_scalar` fails (window of A 10, planted 12); `window_planted` passes |

Nothing failed and nothing disagrees with #140's text.

### The `abscut` sectors on the three machines

The sectors where `--mutate=abscut` fires are the ones where `np.abs(array) − abs(scalar)` at the cut is negative on that machine
(the `−` column of retab's table; `signs.sh` lists the three machines side by side in `signs_table.txt`).

| machine | σR = 8 (m) | σR = 16 (m) | count |
|---|---|---|---|
| rpi5 (aarch64 Linux) | 13/2, 17/2 | 1/2, 7/2, 11/2, 15/2 | 6 |
| Mac (arm64 macOS) | 7/2, 13/2, 15/2, 17/2 | 1/2, 7/2, 11/2 | 7 |
| dh610 (x86-64 Linux) | 3/2, 15/2, 17/2 | 1/2, 7/2, 11/2, 15/2 | 7 |

The three machines have three different sets, and one csv. The abscut csvs differ accordingly (`diff_abscut_vs_rpi5.txt`,
`diff_abscut_vs_mac.txt`; the window of A in the failing sectors, and the symmetry value where the pair's inclusion changes it).

Two observations.

- σR = 16's arrays and sector log came from this machine. The four σR = 16 sectors where `abscut` fires here (m = 1/2, 7/2, 11/2,
  15/2) are the four where §7's old table (the log) left the cut's pair out (A window 20, 16, 16, 12). #140 had inferred that from
  rpi5's identical set; here it is observed on the machine that wrote the log. σR = 8's log came from the laptop, which is not
  this machine, and its set here (3/2, 15/2, 17/2) is not the log's (7/2, 13/2, 15/2, 17/2): that part of the inference is
  still untested.
- P2's seeded search found the pair 0.448439+0.343368i here, the same as on the Mac, and 0.455509+0.374953i on rpi5. On every machine
  the `np.abs(array)` of the pair is one ulp below `abs(scalar)`, so P2 is not vacuous on any of the three.

Files: `retab_dh610.csv` (= rpi5's and the Mac's), `retab_dh610.log`, `retab_dh610_abscut.csv` and `.log`, `window.log`,
`window_abscut.log`, `run.sh`, `run.log`, `signs.sh`, `signs_table.txt`, `diff_abscut_vs_rpi5.txt`, `diff_abscut_vs_mac.txt`. There
is no `diff_*.txt` for the unmutated csv: it has no difference.
