# I88-rpi5: run logs of the fns11 part and its mutations in notes/warp/frank_loss.py (#88)

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), one process at a time, `nice -n 10`,
`OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/88
Checkout: `~/Source/negative-mass-i88`, branch `wip/i88-fns11-checks`, from origin/main 253eaaf.
Python: `~/Source/negative-mass-venv314/bin/python` (3.14.10, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0).

Written 2026-12-19, before the first run of record of the port. Every command runs from the repository root of the
checkout. The reference run of the scratch script below was started a few minutes earlier, since it is #76's script
unchanged and does not depend on the predictions.

## What is run

The scratch script of #76 (`fns11_check.py`, in #76's summary comment) is folded into `notes/warp/frank_loss.py` as the
part `fns11`: 14 checks, the scratch script's 15 without `reduction_4_to_2`, which `reduce`'s `reduction` already covers
(it also checks the converse direction, and `--mutate=g0block` already makes it fail).

    python notes/warp/frank_loss.py --part=fns11
    python notes/warp/frank_loss.py --part=fns11 --mutate=<name>      for each mutation below, one process each
    python notes/warp/frank_loss.py --controls

## Predictions, written before the runs

Pass criteria for the mutations of #76's table: the run exits 1 and the checks that FAIL are exactly the named ones. The
unmutated run exits 0 with 14 of 14 checks passing.

| mutation | what it breaks | checks that must fail, and no others |
|---|---|---|
| `sigma` | sigma in place of sigma-bar in Eq. (3.1) | `fns11_3_1_is_sigmabar_grad`, `fns11_3_1_paper_solution` |
| `chisign` | -1/2 chi_F in the Pauli form | `pauli_form_equiv` |
| `conj` | C without the complex conjugation | `conjugation_exchanges_blocks` |
| `frame` | lambda' = L lambda_0 in place of L^-1 lambda_0 | `bent_plane_eq21` |
| `conf` | chi_ab = -P grad t | `conformal_law`, `chi_expanding` |
| `trk` | K = +grad n | `K_is_sym_grad_beta`, `chiF_equals_minus_trK` |
| `lower` | one epsilon flipped in index lowering | `spin_vector_lowering` |

#76's table gives no mutation for four of its checks, `spin_vector_norm`, `boost_generator`, `bent_plane_frame` and
`bent_plane_chiF`, and AGENTS.md asks for one per new check. Three mutations are added for them, beyond the seven of the
task. They are not in #76's table, so the pass criterion is that the named checks fail, with the others listed.

| mutation | what it breaks | checks that must fail |
|---|---|---|
| `norm` | drops the factor 2 in V_a V^a = 2 det V^{AA'} | `spin_vector_norm` (predicted alone) |
| `boost` | L t L^-1 in place of the congruence L t L^dagger | `boost_generator` (predicted alone) |
| `tangent` | tangent (cosh, sinh) in place of (sinh, cosh) | `bent_plane_frame`, `bent_plane_chiF`; `bent_plane_eq21` follows because it uses chi_F of the bent plane |

`--controls` must exit 0: the old seven controls and the ten new ones all fire, and the baseline of `--part=fns11` passes.
A control fires when the mutated run exits 1, every named check fails in it, and no named check fails unmutated.

## Reference

`ref/` holds the scratch script of #76 as posted, run unchanged here (plain and `--controls`), to compare the port's
check results with the original's on this machine.

## Results

Run 2026-12-19 on rpi5-ubuntu from the checkout at 0833517 (`run/launch.log`), by `launch_i88.sh`, one process at a time.
`python3 compare_i88.py` (output in `run/compare.txt`) checks every log against the predictions above and exits 0.

| run | exit | wall time | max RSS | result |
|---|---|---|---|---|
| `--part=fns11` | 0 | 41.69 s | 0.11 GiB | 14 of 14 PASS |
| `--mutate=sigma` | 1 | 42.02 s | 0.11 GiB | fails the 2 predicted |
| `--mutate=chisign` | 1 | 41.94 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=conj` | 1 | 41.18 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=frame` | 1 | 41.07 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=conf` | 1 | 41.54 s | 0.11 GiB | fails the 2 predicted |
| `--mutate=trk` | 1 | 42.06 s | 0.11 GiB | fails the 2 predicted |
| `--mutate=lower` | 1 | 41.49 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=norm` | 1 | 41.82 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=boost` | 1 | 41.53 s | 0.11 GiB | fails the 1 predicted |
| `--mutate=tangent` | 1 | 41.17 s | 0.11 GiB | fails the 3 predicted |
| `--controls` | 0 | 2935.05 s | 1.82 GiB | 17 of 17 fired |

The seven mutations of #76's table fail the same checks as the scratch script of #76 does (`ref/ref_controls.log`).
Unchanged scratch script on this machine: `ref/ref_plain.log`, 15 of 15 PASS, 42.89 s, 0.06 GiB; `ref/ref_controls.log`,
8 of 8 fired, 379.08 s.

In `--controls`, the old Krylov controls take longer here than on the Mac (`half` 916 s against 160 s, `vscale` 357 s and
`Jsign` 358 s against 56 s), and each fns11 control takes 41 to 42 s. `update_output.py` writes the two sections of
`notes/warp/frank_loss_output.txt` from `run/`, converting `/usr/bin/time -v` to the Mac file's wall time and GiB lines.

Differences from the scratch script of #76: `reduction_4_to_2` is not ported (`reduce`'s `reduction` covers it, and
`--mutate=g0block` there fails `reduction`, `divxi` and `clifford`, where the scratch script's `g0block` failed only
`reduction_4_to_2`); the three extra mutations `norm`, `boost` and `tangent`; and the port needs 0.11 GiB where the
scratch script needs 0.06 GiB, since `frank_loss.py` imports numpy and scipy.
