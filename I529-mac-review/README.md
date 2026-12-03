# I529-mac-review: the coordinator's cross-machine recheck of #529's independent static-star solver

Machine: the coordinator's Mac (arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/529. Code: branch `wip/i529-background` at
e9d9287, review worktree, unchanged; `--log-dir` and `--out-dir` point into this folder. Data: `I6-mac/stars/snap` (read only).
Script: `rc529.sh`.

## Criteria (declared by the coordinator before any run of rc529.sh, 2026-12-03)

- RC1: `indep_star529_run.py --run=real --alpha=1.30` exits 0 on the Mac, and its R3 values equal the Pi's (ω 0.4328271210967,
  M −6.501539941048, printed in #529's closing comment) within 1e-12 in ω and 1e-11 in M.
- RC2: `--run=compare --alpha=1.30` reproduces the Pi's C2 gap (snapshot minus own M = −4.95e-8) within 1e-11, and exits 1 on C2 as on
  the Pi.
- RC3 (mutation): `--run=real --alpha=1.30 --mutate=qeps` exits 1.

## Run record

2026-12-03, the coordinator's Mac, `~/Source/negative-mass/.venv`, one BLAS thread, nice 10; review worktree at e9d9287. Logs: `rc1.out`,
`rc2.out`, `rc3_qeps.out` and the driver's own `logs/`, `data/`.

| check | result |
|---|---|
| RC1, `--run=real --alpha=1.30` | R1 to R8 pass, exit 0; R3 ω 0.4328271210967 and M −6.501539941048, equal to the Pi's printed digits: pass |
| RC2, `--run=compare --alpha=1.30` | snapshot minus own: ω 2.012e-10, M −4.948e-08, equal to the Pi's log line; C2 fails, exit 1, as on the Pi: pass |
| RC3, `--mutate=qeps` | "FIRED on M1", exit 1: pass |

Amendment A1 (my sequencing error, not the code's): rc529.sh first ran RC3 in parallel with RC1, and the mutated run needs RC1's
`data/real_1.3000.json`, so it crashed with FileNotFoundError before any check (`rc3_qeps_attempt0_crash.out`, kept). RC3 was rerun alone
after RC1, with the same command; that run is the record.
