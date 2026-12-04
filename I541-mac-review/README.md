# I541-mac-review: coordinator's rerun and recheck of #541 (mini-star background to 1e-13, binary128 replicates, #6's reference)

Machine: Mac (coordinator), plus reruns on rpi5-ubuntu (binary128 needs aarch64's longdouble). Issue:
https://github.com/nmoinvaz/negative-mass/issues/541. Code under review: branch `wip/i541-background` 0d1b7b0. Raw: `I541-rpi5` 7b5512b8.

## Criteria (declared 2026-12-04, before any rerun or recheck below)

| id | what | pass | mutation (must fail) |
|---|---|---|---|
| RR1 | the readers rerun on the Mac with the logged argv (paths moved to this machine): `p2_r_prim_Ga`, `p2_r_prim_Gb`, `p2_r_prim_S70` (`indep_bg541_s.py`), `p3_spread_3a` (`indep_bg541_ref6_spread.py`) | each output equal to its log except the header; exit codes equal (Gb exit 1, as recorded) | none (readers of logs) |
| K1 | independent ODE check of `data/bg541_R120.npz`: from the stored (psi, u, m, nu) at a node, integrate #6's own static-star equations (`background.odes`, mini star: `mini_bs` sets LAM = MU = 0, eps = +1, w = 0.853087) with DOP853 (rtol 1e-13, atol 1e-16) to the stored node about 0.5 further on, for 180 such segments spread over [0.01, 90] | max over segments and components of \|y_IVP - y_stored\| / max(1, \|y_stored\|) <= 1e-11 | `--mutate=w`: w (1 + 1e-8) in the equations must fail |
| K2 | M of `bg541_R120` (par Mext) against #6's own mini star (M = 0.6330008426818, R = 50, tol 1e-9; I532-mac-review K2) and #532's R130 (0.6330008426773865) | \|M - M_#6\| <= 1e-10; the difference from R130 reported | `--mutate=M`: M + 1e-9 must fail |
| K3a | rpi5 rerun (my own worktree at 0d1b7b0, `run_job.sh` environment of #532: one BLAS thread, nice 10) of `p2_c_A_3a_L80_N721` and `p2_c_B_3a_L80_N721` with the logged argv: the pair whose Re s differ by 6.9e-8 on backgrounds that agree to 3.3e-16 | each located s within 1e-15 of its log (the scatter is deterministic, not run-to-run noise) | `--mutate=shift`: the log's s + 1e-12 must fail |
| K3b | rpi5 run of record of #541's development claim: A at (80, 721) with the constant 1e-11 added to the stored u (`indep_bg541_shift.py`) | \|z_shift - z_A\| <= 1e-10 (development: 4.5e-12) | `--mutate=old`: comparison with #532's old-background zero of the same cell (`I532-rpi5/logs/real/P1_3a_L80_N721.log`) must fail |
| R1 | reading, no bar: A at (80, 721) with 1e-11 added to u at alternate stored nodes (+1e-11, -1e-11, ..., yp rows unchanged), to see whether a non-smooth perturbation of the size of the smooth one moves the zero more | printed: \|z - z_A\| | none |

K1 shares with #541 only the equations' content; the integrator, the code of the equations (#6's `background.odes`) and the
check's method are not #541's. RR1 and K3a rerun #541's own code; K3b repeats its development reading as a run of record; R1 is a
reading for #542.

## Results (2026-12-04; logs in `logs/`, rpi5 logs in `rpi5/`)

| id | result | verdict |
|---|---|---|
| RR1 | `RR1_*`: the four outputs equal their logs (Gb exit 1 as recorded) | PASS |
| K1 | `v2_K1`: 180 segments, max scaled difference 1.665e-15 (bar 1e-11); `v3_K1_mut_w` 1.56e-8, exit 1 | PASS, mutation fires |
| K2 | `K2`: M = 0.6330008426771394, minus #6's star -4.66e-12, minus #532's R130 -2.47e-13; `v3_K2_mut_M` exit 1 | PASS, mutation fires |
| K3a | A and B at (80, 721) bit for bit (difference 0); A - B = +6.90e-8 in Re s, +2.6e-9 in Im s; `shift` exit 1 | PASS, mutation fires |
| K3b | u + 1e-11 (smooth): the zero moves 4.45e-12 (bar 1e-10); `old` (#532's R130 zero) 1.90e-6, exit 1 | PASS, mutation fires |
| R1 | u +-1e-11 at alternate stored nodes (yp unchanged): Newton from 0.1335j converges (residual 3.4e-30) to -1.225e-3 + 0.131564 i, 2.06e-3 from the unperturbed zero | reading |

R1 does not separate a moved zero from another zero reached from the same start. Either way, the system is far more sensitive
to a node-scale perturbation of the background than to a smooth one of the same size (4.5e-12 against 2e-3).

Deviations from the declaration, kept with their logs:
- K1's segments start at the file's first node r = 0.001, not 0.01.
- `K1.log`, `K1_mut_w.log`, `K2_mut_M.log`, `v2_K1_mut_w.log`, `v2_K2_mut_M.log` are failed attempts. Two causes: `background.odes`
  returns shape (4, 1) for a (4,) input, and zsh does not split an unquoted variable, so the mutations were passed as one
  argument. No bar changed. `K2.log` is a valid run.
