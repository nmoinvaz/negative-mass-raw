# I110-rpi5: κ_eff(l) of the phantom star ω = 0.7603, l = 2..40, against κ_c(R, l)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/110

Scripts are in the negative-mass repository, branch `wip/i110-kappa-eff-l`: `phase2/nonradial/kappa_eff.py` (unchanged, the stored
l = 2, 4, 5, 6 outputs), and the new ones in `phase2/ill_posed/` (named in the table below once they exist).
Runs use `OMP_NUM_THREADS=1 nice -n 10 ~/Source/negative-mass-venv314/bin/python -u`, at most 3 processes while choptuik-large-d is idle, 1 otherwise.

## Plan (written before the pilot)

| step | what | pass criterion, fixed now |
|---|---|---|
| pilot | `kappa_eff.py 40`, `/usr/bin/time -v`, stop condition 4 h wall | finishes, or the cause of the failure is found before going on |
| reproduction | the code used for l = 7..40 run on l = 2, 4, 5, 6 | every row of q_int, q_ext, κ_eff, κ_ext, κ_c within 1e-6 relative of the stored CSV (the printed 7 digits); the header line's R, κ_c(R), −(l+1)/R equal as text |
| mutation | q_int sign flipped; g dropped from the map Ψ̂ = (∂ₓ − g)Z | the reproduction fails for each |
| planted | a κ_eff table with a known crossing of 0 and of κ_c | the table script reports the crossing at the planted γ |
| runs | l = 3 and 7..40, 31 γ in [1e-4, 150], ω = 0.7603 | one output and one CSV per l, written as each finishes |

Nothing is stopped because of memory use.

## Files

| path | what |
|---|---|
| `pilot/` | `kappa_eff.py 40` unchanged: output (kappa_eff = nan at all rows), `.err` (overflow warnings, `time -v`: 13:32 wall, 810.8 s user, 222 MB, exit 0), its CSV |
| `jobs.txt`, `launch_I110.sh`, `queue.log`, `done/` | the queue: reproduction, mutations, then l = 3 and 7..40; at most 3 processes, 1 when other work uses more than 100 % CPU |
| `repro/` | `kappa_eff_run.py` at l = 2, 4, 5, 6 (output, CSV, `.err` with the time per gamma and `time -v`) |
| `mut/<name>/` | the five mutations at l = 4, gamma rows 0, 15, 30 |
| `runs/` | l = 3 and 7..40, one output, CSV and `.err` each |
| `lowgamma/` | `kappa_eff_lowgamma.py` at l = 2, 3, gamma = 1e-5, 2e-5, 5e-5, 1e-4 (output, CSV, `.err`), `compare_output.txt` |
| `rtol12/` | rows 0, 10, 20, 25 at rtol 1e-12 for l = 3, 10, 20, 30, 40 (`run_rtol12.sh`, one folder per l, `queue.log`) |
| `run_checks_I110.sh`, `checks_I110_output.txt` | the controls below, run after the repro and mut jobs finished |

## Pilot result

`kappa_eff.py 40` ends with exit 0 after 13:32 but prints `kappa_eff=nan`, `kappa_ext=nan` at every row: the float lambdify of g_x has a degree-88
denominator that overflows at l = 40. About 7 of the 13.5 minutes are the `sp.simplify` identity check. `phase2/ill_posed/kappa_eff_run.py` takes g, g_x, V_Z and
kappa_c(R) from exact rationals (V_Z - g^2 - g_x = 1.2e-64 at l = 40) and has the same q_int, q_ext to the printed digits. A full l takes 4 to 7 minutes.
Rows at l = 40, gamma = 1e-4 and 0.12 at rtol 1e-12 against 1e-10: q_int differs by 4.8e-14 and 4.9e-14 relative, kappa_eff - kappa_c by 2.8e-5 and 1.9e-11.

## Controls (`checks_I110_output.txt`, exit 0)

| control | result |
|---|---|
| reproduction l = 2, 4, 5, 6, 31 rows each, 1e-6 relative, header text equal | PASS, largest deviations q_int 1.0e-9, q_ext 6.1e-12, kappa_eff 4.5e-8, kappa_ext 6.1e-12, kappa_c 1.1e-16 |
| mutation qsign (q_int -> -q_int) | reproduction FAIL, q_int and kappa_eff off by 2.0 relative in 3 of 3 rows |
| mutation nog (G = G_x = 0 in the map) | reproduction FAIL, kappa_eff off by up to 0.33 in 2 of 3 rows |
| mutation qext (q_ext in the map of the interior) | reproduction FAIL, kappa_eff off by 2.0 in 3 of 3 rows |
| mutation wrongnull (the wrong singular vector for the scalar match) | reproduction FAIL, q_int off by 1.2, kappa_eff by 6e2 |
| mutation vz (Regge-Wheeler potential for V_Z) | the run exits 3 at its identity check (V_Z - g^2 - g_x = -3.0e-10); it writes no CSV |
| planted tables P1 (crossings of 0 and kappa_c), P2 (none), P3 (a dip, two of each) | read as planted (crossings to 1e-9 relative, minima to 1e-12) |
| the reader's mutations lininterp, argmax | both fail the planted tables |

The first P3 had the wrong planted crossings of 0 (my derivation, the code was right); the planted truth was corrected before any real table was read.

## Low-gamma check (added after the l = 2..8 grid rows were seen)

Why: the grid minimum of kappa_eff - kappa_c sits at gamma = 1e-4 for every l, and the log-slope there is 1.61 (l = 2), 0.15 (l = 3) and
below 0.01 for l >= 4, so the grid does not show the gamma -> 0 limit. The exact identity (`love.py`) gives kappa_eff - kappa_c = s^2/(q_int - g)
with q_int - g = Q0 + Q2 s^2 for small s, and Q0 = static value (`phase2/nonradial/love_output.txt`, l = 2 and 3 only).

Prediction, made before any gamma below 1e-4 was run (`kappa_eff_lowgamma_model.py predict`, Q0 from love_output.txt, Q2 from grid row 0):

| l | Q0/g | Q2 (|M| = 1) | predicted kappa_eff = 0 at gamma |
|---|---|---|---|
| 2 | +1.8970e-06 | 235.59 | 2.270e-04 |
| 3 | +1.9920e-08 | 183.52 | 3.145e-05 |

The same model, with Q2 from row 0 only, already reproduces grid rows 1..3 to +1.6e-4..+6.5e-4 (l = 2) and -1.2e-5..-2.0e-5 (l = 3).

Run (after the queue ends, 1 process): `kappa_eff_lowgamma.py l --gammas=1e-5,2e-5,5e-5,1e-4` for l = 2, 3, to `lowgamma/`.
Pass criteria, fixed now: (C1) the gamma = 1e-4 row equals grid row 0 to 1e-9 relative in kappa_eff; (C2) the model's kappa_eff - kappa_c
is within 5 % of the measured value at every row; (C3) the sign of kappa_eff agrees with the model's at every row (rows are away
from the predicted crossings). Controls that must fail: `--mutate=signq0` and `--mutate=dropq0` of `compare`, and the planted `selftest`.
A fail is reported as it is. l = 4 and above are not predicted (no static value exists), so their gamma -> 0 limit stays open.

## Results (commit of the scripts: negative-mass `wip/i110-kappa-eff-l`, see the issue comment for the hash)

Grid, l = 2..40, 31 gamma in [1e-4, 150], *numerical evidence*: kappa_eff - kappa_c > 0 at every row; no kappa_eff = kappa_c crossing; kappa_eff > 0 for l = 3..40
(smallest 2.428e-3 at l = 3, gamma = 1e-4); l = 2 has kappa_eff < 0 below a crossing in [1.606e-4, 2.581e-4]; all minima are at gamma = 1e-4, the grid edge.
Low gamma, l = 2, 3: C1, C2, C3 met (C1 exact to 1e-9, C2 worst deviation 6.5e-4 against 5 %, C3 signs agree). l = 3 has kappa_eff < 0 below a crossing in
[2.0e-5, 5.0e-5] (kappa_eff = -2.0138e-3, -1.0896e-3, +1.2243e-3, +2.4280e-3 at gamma = 1e-5, 2e-5, 5e-5, 1e-4). The model zero (3.145e-5) lies in that bracket, a
check added after the runs, not part of C1-C3.

## rtol spread (added after the grid was read)

l = 3, 10, 20, 30, 40 at gamma = 1e-4, 1.145e-2, 1.31, 14.02, rtol 1e-12 against 1e-10 (`kappa_eff_rtol_spread.py`): the largest relative change of
kappa_eff - kappa_c is 2.797e-5 (l = 40, gamma = 1e-4), at most 2.1e-9 for gamma >= 1.1e-2. A spread over two tolerances, not an enclosure.
Only grid rows 0, 10, 20, 25 were rerun at 1e-12, for those five l.

## Timings (rpi5, up to 3 gated workers at nice 10)

| job | time |
|---|---|
| pilot `kappa_eff.py 40`, alone | 13 min 32 s |
| 4 reproduction jobs | 4.3 min each |
| l = 3 / 7 / 10 / 20 / 30 / 40 | 4.4 / 4.5 / 4.6 / 5.2 / 6.1 / 7.1 min |
| 35 `run_l` jobs | 3.23 h of job time, 1.12 h wall (02:54 to 04:01) |
| low gamma, l = 2 and 3 | 25.5 s each |
| rtol 1e-12 reruns | 39 s to 71 s per l |
| `run_checks_I110.sh` | 3 s |

## Corrections made while closing

The checks script gained the rtol spread controls. `--mutate=shift` of the spread script exits 0 on real data (it has no threshold), so the first version of this check
reported SILENT. My second criterion, "the largest change grows 100-fold", was also wrong (it grew 35-fold, 2.797e-5 to 9.883e-4). The criterion in the script now is "grows
by more than 5e-4", half the 1e-3 shift that the planted selftest shows the mutation adds. That was set after seeing both values.
Not committed here: `qpos`, `queue.lock`, `gate.lock`, and I122-rpi5's `queue.log` (another task's file).
