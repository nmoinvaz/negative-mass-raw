# I242-negative-mass-sprite1: argument-principle counts of the black universes' polar modes in the complex W plane

Machine: Fly sprite `negative-mass-sprite1` (8 cores, at most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/242. Code `notes/black_universe/polar_complex.py` (imports `polar.py` and `stability.py` unchanged),
note `notes/black_universe/polar_complex.md`. Written before the runs of record: the design (`DESIGN.md`, a copy of section 1 of the note at 2026-12-23 23:42 UTC).

## Contents

| path | what |
|---|---|
| `DESIGN.md` | the design, as saved before the planted and member runs; `DESIGN_with_amendments.md` the note's section 1 with A1 to A3 |
| `repro_planted.log`, `repro_probes.log` | `polar.py planted` unchanged (7 PASS); `polar.py` at five real W against #218's stored determinants (exact) |
| `dev/` | exploratory scripts, not of record: `dev1` to `dev11` (real-axis comparison with `polar.py`, the sympy eigenvectors `dev3`, the resonance at W = kappa `dev7`, sizing, the L_sign comparison), `a4_dev` (the four failing problems after the amendment A4) |
| `first_run/` | the first 42 member runs (before A4; four problems fail rule (b)), their logs and the planted logs of the first design |
| `logs_planted_first/` | the first planted and checks logs (P-RHP N = 8 against the declared 4; l = 1 contour of A5 not yet finished) |
| `jobs.txt`, `run_jobs.sh` | the 42 count jobs of record and their runner (4 at a time) |
| `results/` | one JSON per problem of record (`ap_l<ell>_<c>_R1.json`, `..._both.json` for the R2 subset) |
| `logs/` | the logs of the jobs of record; `report.txt` |
| `final/` | `planted.txt`, `checks.txt`, `repro.txt`, `controls.txt` of the final code (`controls_first.txt`: before A7) |
| `control/` | the L_sign control: count (`ap_l2_-0.3_L_sign.json`), `L_sign_dips.txt`, `L_sign_locate.txt`, `L_sign_compare.json`, `L_sign_polar_real.json`; `control_first/` is the discarded first run (A6); `ap_l2_-10_no_fastphase.json` |
| `results_h16/` | the |Im W| <= 16 spot check, R1, c = -10, -0.3, -0.01, l = 1 and 2 |
| `fd_bound_L-1.txt` (in `logs/`) | the finite-difference bound states of the Ellis master equation at L = -1 (A1) |

Run order of record: `repro`; `planted`, `checks`; `run_jobs.sh` (42 jobs); `controls`; `dips`, `locate`, `lsign_compare` under `--mutate=L_sign`; the h = 16 spot check. Commands and exit codes are in `REPORT.md`
(of the task folder) and in the output file `polar_complex_output.txt`.
