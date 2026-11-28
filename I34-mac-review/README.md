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

## Results

| tag | verdict | number | mutation |
|---|---|---|---|
| A1 | pass | `mu_inf_stokes_table.py` on I34-mac, stdout byte-equal to `mu_inf_stokes_output.txt`, exit 0 (`rerun_A1_table.*`) | (byte diff) |
| A2 | pass (after A1 of this review) | `rerun_A2b_result_M3`, 18 zeros at 6 points, largest difference 0 (`ind34_cmp_b.log`) | rec-shift fires (`ind34_cmp_b_mut_rec-shift.log`, exit 1) |
| A3 | pass | `rerun_A3_check_M5`, 6 of 6 check lines equal, all pass (`ind34_cmpcheck.log`) | text fires (exit 1) |
| K1 | pass | mu_3, S_3, mu_5, S_5, zero2, rho_c 19.51, E_5 1.99e-3, bar 2.6e-3 and "consistent with -1" reproduced from the records (`ind34_arith.log`) | rho-l1 fires (exit 1) |

Reported (`ind34_report.log`): every known-answer sequence alternates between M = 3 and M = 5 (lambda = 2: +6.8e-3, -3.5e-4;
zero2 about -2: -1.0e-2, +4.1e-4, ratio 24.2), and so does zero1 about -1 (+3.5e-2, -2.0e-3). Read as an alternating geometric
sequence, mu_inf = -1.00022 (rho_c 19.5) or -1.00055 (zero2's ratio); read as a monotone one, -1.00401 or -1.00361. The declared bar
(+-2.6e-3 about mu_5) contains both readings. mu_5 lies inside the finite-D fits' range [-1.0570, -0.9950]. The note's "Reproduce"
command for `result` lacks `--npts 7`, so it does not reproduce the records (A1 of this review); fixed in the merge.
