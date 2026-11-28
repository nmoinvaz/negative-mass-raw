# I34-mac-review: the coordinator's review of #34 (mu_inf from the D = infinity inner Stokes problem)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/34. Under review: branch
`wip/i34-mu-inf-stokes` at 12f9d1b (`notes/wormhole_next/mu_inf_stokes*.py`, `.md`, output), raw `I34-mac` at 71768800,
CLD read only from the runner's clone `~/Source/negative-mass-i34-cld` at 82e991a0. Reruns at `nice -n 10` with the
runner's `runrec.sh` conventions (stdout `.log`, stderr `.err`, exit code `.rc`, nothing overwritten), into this folder.

Criteria, written before any rerun or any run of `ind34.py`:

| tag | what | passes when | mutation (fires by construction) |
|---|---|---|---|
| A1 | rerun `mu_inf_stokes_table.py` on `I34-mac` | its stdout equals `mu_inf_stokes_output.txt` of 12f9d1b byte for byte, exit 0 | none: a byte diff |
| A2 | rerun `mu_inf_stokes.py result --M 3` on the runner's 3 x 2 grid (r1 0.18, 0.20, 0.22; rtol 1e-12, 1e-13) with `bg_M3_run01.json` | zero1, zero2 and boost at all six points equal `run_result.jsonl`'s M = 3 records within 1e-12 | `ind34.py cmp --mutate=rec-shift` adds 1e-11 to one stored zero1: must fail |
| A3 | rerun `mu_inf_stokes.py check --M 5` with `bg_M5_run01.json` | exit 0, and every check line's text equals `run_check.jsonl`'s M = 5 record | `ind34.py cmpcheck --mutate=text` alters one stored text: must fail |
| K1 | `ind34.py arith`: from `run_result.jsonl` and `run_check.jsonl` alone, in its own code (imports nothing from the repository), mu_M (mean of zero1 over the points with |boost| <= 1e-4), S_M (half range), zero2's mean, rho_c = |lambda_3 - 2| / |lambda_5 - 2| from K4's lambda = 2 texts, E_5 = |mu_5 - mu_3| / (rho_c - 1), the bar E_5 + S_5 and R3's verdict | each equals the number `mu_inf_stokes_output.txt` prints to half a unit of its last printed digit, and the verdict is the same | `--mutate=rho-l1` takes rho_c from lambda = 1 instead (|1 - lambda_3| / |1 - lambda_5| = 4.8e-11 / 5.1e-5 = 9e-7, so E_5 = |mu_5 - mu_3| / (rho_c - 1) = -3.7e-2 and the printed E_M = 1.99e-03 is not reproduced): must fail |

Reported, not gated (no pass criterion; they inform the review text):

- R-a. The sign pattern of the M = 3 and M = 5 errors of the planted lambda = 0, 1, 2 (K4) and of zero2 about -2.
- R-b. Two readings of the same two terms: a monotone geometric sequence (the runner's E_5 used as a signed correction,
  mu_inf = mu_5 + (mu_5 - mu_3) / (rho_c - 1)) and an alternating one (e_5 = -e_3 / rho_c, as lambda = 2 does), each
  with rho_c = 19.5 and with zero2's own ratio.
- R-c. mu_5 against the finite-D fits of `notes/wormhole_next/ghost_mu_table.log` (CLD's finite-D determinant; shares no
  code with the inner solver), whose own range is quoted, not refitted.

## Amendment A1 (after the first A2 rerun; no bar changed)

The first A2 rerun (`rerun_A2_result_M3.*`, `rerun_result.jsonl`) omitted `--npts 7`, which the runs of record used (the README's
"mu grid: 7 points"; the runner's command was `result --M 3 --bg .../bg_M3_run01.json --r1s 0.18,0.2,0.22 --rtols 1e-12,1e-13
--npts 7`). With the default 11 points Brent starts from other brackets, and its zeros differ from the records by up to 8.1e-9
(zero1) and 1.9e-7 (zero2); that A2 check fails and is kept (`ind34_cmp.log`). Two runs of one point with 11 points are equal bit
for bit (`det_r02_t12_run1`, `_run2`), so the code is deterministic on this machine. A2 is rerun with `--npts 7` as
`rerun_A2b_result_M3` into `rerun_b_result.jsonl`, same bar (1e-12). Finding for the review either way: the zeros depend on the
sampling grid at the root finder's tolerance, up to 8e-9 for zero1, three times S_3 = 2.6e-9.
