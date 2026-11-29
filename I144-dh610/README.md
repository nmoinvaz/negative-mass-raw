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

