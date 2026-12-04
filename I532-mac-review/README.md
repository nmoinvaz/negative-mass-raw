# I532-mac-review: coordinator's rerun and recheck of #532 (l = 3 zeros by contour moment and binary128 Newton)

Machine: Mac (coordinator), plus one rerun on rpi5-ubuntu (binary128 needs aarch64's longdouble; on the Mac numpy's
longdouble is double). Issue: https://github.com/nmoinvaz/negative-mass/issues/532. Code under review: branch
`wip/i532-moment` 380a624 (scripts unchanged since 38f6cb1, the commit of the runs of record). Raw: `I532-rpi5` 3636b268.

## Criteria (declared 2026-12-03, before any rerun or recheck below)

| id | what | pass | mutation (must fail) |
|---|---|---|---|
| RR1 | `indep_moment532_record.py --raw <I532-rpi5> --stage all` on the Mac | stdout equal to the committed `indep_moment532_output.txt` | none (a reader of logs) |
| RR2 | `indep_moment532_bg2.py` B0 on the Mac with R130 vs R150 (double only) | exit 0 | `--mutate tailk` exit 1 |
| K1 | #501/#528/#531's stored mini star (`I501-rpi5/data/minibs_own_star.npz`, R = 60) through `OwnBG.arrays`, the call `Problem` makes; k = sqrt(1 - 0.853087^2) computed here | \|u(70) + k\| > 1 (the background beyond r = 60 is not the star's tail) and \|u(55) + k\| < 0.05 (inside the domain it is) | `--mutate=r59`: the beyond-test at r = 59 must fail |
| K2 | independent star solver: #6's mini star built as `polish_zero.py --mini` builds it (`mini_bs.star_from_shoot(0.08)`, three `background.solve_star(0.853087, +1, R=st.R)`), its M against #532's R130 M = 0.6330008426773865 | \|dM\| <= 1e-7 | `--mutate=M`: R130's M + 1e-6 must fail |
| K3 | rerun on rpi5 (my detached worktree at 380a624, the runner's `run_job.sh` environment: one BLAS thread, nice 10) of `P1_3a_L70_N631` and `P1_3a_L80_N721` with the logged argv | located s within 1e-15 of the log's, converged as logged, offsets 9.20e-07 and 1.88e-06 reproduced | `--mutate=shift`: the log's s + 1e-12 must fail |

K2 shares with #532 only the star equations (both solve psi, u, m, nu with u(R) = -k - 1/R); the solvers, shooting
start and outer radius (50 against 130) differ. K1 shares #501's loader, which is the object under test. RR1, RR2 and K3
are reruns of #532's own code, not independent checks.

## Results (2026-12-04; files in this folder)

| id | result | verdict |
|---|---|---|
| RR1 | `RR1_output.txt` equal to the committed `indep_moment532_output.txt` (exit 1, as the record: "not met" is a result) | PASS |
| RR2 | `RR2_B0.txt` exit 0 (B0c R130 vs R150 7.8e-12 in A, 4.7e-12 in u; B0d du(55)/du(59) 0.01664 against exp(-8k) 0.01539); `tailk` exit 1 | PASS, mutation fires |
| K1 | `K1.txt`: u(55) = -0.529636 (\|u + k\| 7.9e-3), u(70) = -2.947329 (\|u + k\| 2.43); `r59` exit 1 (u(59) = -0.532456) | PASS, mutation fires |
| K2 | `K2.txt`: #6's mini star (R 50, 1364 nodes) M = 0.6330008426818 against R130's 0.6330008426773865, dM +4.4e-12; `M` exit 1 | PASS, mutation fires |
| K3 | `K3.txt`, logs in `rpi5/` (`rpi5/k3.sh`): both cells bit for bit (\|s - s_record\| 0), its 6 and 7, offsets 9.20e-07 and 1.88e-06; `shift` exit 1 | PASS, mutation fires |

Script fix before K2 first ran to completion: the R130 file keeps M as `par["Mext"]` (a JSON string); the first draft read a
key `M` and stopped with a type error before printing a verdict.
