# I501-mac-review: the coordinator's cross-machine recheck of #501's independent polar solver

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/501. Code: the runner's branch
`wip/i501-indep-polar` at 27738c2, in a review worktree, unchanged. Data: `I6-mac/stars/snap` (read only). Runner's raw: `I501-rpi5`
at d4eacd9f. Script: `rc501.sh` in this folder; logs beside it.

## What is shared

With the runner's runs: everything but the machine. With #6's solver: what `I501-rpi5/README.md` records (the model, the snapshots,
the gauge, the Moncrief map of the outgoing condition, the reference values, the runner's memory of #502 to #520). The independence
of the new code was checked here by reading its imports: it imports only numpy, scipy, sympy and its own `indep_polar501*` modules,
and names #6's files only in comments and in `indep_polar501_compare.py`, which reads the equations of record as data.

## Criteria (declared by the coordinator before any run of rc501.sh, 2026-12-02)

- RC1: `indep_polar501.py --case t10 --N 541 --L 60` (α₀ = 1.30) on the Mac gives s within 1e-10 of the Pi's
  9.926838544073e-05 + 1.906807296608e-02i (`logs/t10/G_L60_N541.log`), with Re s > 0.
- RC2: with `I501_SNAP` at `star_a1.1000.npz`, `--case t10 --N 451 --L 50 --s0 1.4415e-4+0.0528j` (α₀ = 1.10) gives s within 1e-9 of
  the Pi's 1.441502263494e-04 + 5.283094642579e-02i (`logs/t10/H_L50_N451.log`), with Re s > 0.
- RC3 (a grid the runner did not run): α₀ = 1.30 at `--N 721 --L 70` gives s within 1e-7 of RC1's, with Re s > 0.
- RC4 (mutation): RC1's command with `--mutate=qsign` moves s by at least 1e-7 from RC1's, or finds no root.

## Run record

2026-12-02, the coordinator's Mac, `~/Source/negative-mass/.venv`, one BLAS thread, nice 10; review worktree at 27738c2.
`bash rc501.sh ~/Source/negative-mass-i501-review`; logs `rc1.log` to `rc4_qsign.log`. rc501.sh was not changed between runs.

| check | Mac | against | result |
|---|---|---|---|
| RC1, α₀ 1.30, N 541, L 60 | 9.926838544138e-05 + 1.906807296607e-02i | Pi: 6.5e-16 | pass, Re s > 0 |
| RC2, α₀ 1.10, N 451, L 50 | 1.441502263495e-04 + 5.283094642579e-02i | Pi: 1e-16 | pass, Re s > 0 |
| RC3, α₀ 1.30, N 721, L 70 | 9.926837971869e-05 + 1.906807291995e-02i | RC1: 4.6e-11 | pass, Re s > 0 |
| RC4, RC1 with `qsign` | 1.511673636495e-04 − 2.092654221096e-01i | RC1: 0.23 | fires |

Each solve took 10 to 36 s.
