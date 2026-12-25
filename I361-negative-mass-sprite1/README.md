# I361-negative-mass-sprite1: the first 1/n correction of mu from the inner problem (raw output)

Machine: `sprite1`, a Fly sprite (8 cores, slow; at most 4 processes of mine, `nice -n 10`, `OMP_NUM_THREADS=1`),
runner of the negative-mass coordinator, issue https://github.com/nmoinvaz/negative-mass/issues/361.

Code: worktree `~/w361` (main at f402220), `notes/wormhole_next/mu_first_order.py`, importing `mu_inf_stokes.py`
(#34, unchanged) and choptuik-large-d (CLD, clone `~/cld360` at 4a0f3829b, read only): `solver/inner_pert/first_order_jet.py`
(the jet model), `solver/inner_stokes/inner_np.py` (through `mu_inf_stokes.py`). Python `~/venv/bin/python`, numpy 2.5.4,
scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0, `PYTHONDONTWRITEBYTECODE=1`.

Design (planted cases, controls, mutations, grids, pass rules): `notes/wormhole_next/mu_first_order.md`, section
"Design", saved as `~/out361/DESIGN.md` before any run of record. Files named `pilot_*` and `dev_*` are the pilot timing
and the development runs that computed the mutations' expected effects; `run_*` are the runs of record; `expl_*` have no
declared criterion. Every run is `NAME.log` (stdout), `NAME.err`, `NAME.rc` (exit code); reruns are numbered, nothing is
overwritten.

## Contents

- `pilot_*`: timing of the M = 3 and 5 jet passes, and P0 with its mutation (exit 0 and 1).
- `dev_*`: development runs. `dev_check_M5_a`, `_b` (K1 at M = 5 with #34's refined x: −24.1466, the failure), `dev_diag_w1_M5`
  (the diagnosis: x of #34 against x of CLD), `dev_check_M5_cldx` (K1 to P1 at M = 5 with CLD's x), `dev_mut_*` and
  `dev_flat*` (the mutations' computed effects), `dev_result_*` (first results; `dev_result_M5_cld` was stopped, see
  `.stopped`). `dev_check_M3_a.*` is overwritten by a rerun that bash made when `runrec.sh` was rewritten while it ran;
  not usable. `dev_check_M3_b`, `_c` ran earlier versions of the code (before the deflated Newton derivative and the
  null-vector normalization were fixed); `_c` was killed (rc 143).
- `run_*`: runs of record. `run_M3_r*` (M = 3 grid, background A), `run_M5_cld_r*` and `run_M5_i34_r*` (M = 5 grid,
  backgrounds B and A; `run_M5_cld_r0.22` was stopped after its first point failed to converge, see `.stopped`),
  `run_check_M3`, `run_check_M5_cld`, `run_flat`, `run_p0*`, `run_mut_*` and `run_flat_mut_*` (mutations, expected exit 1;
  `run_flat_mut_q1y` exits 0, as declared in the revision of the design). `*.jsonl` are the records the `table` command reads.
- `expl_*`: exploratory, no declared criterion: `expl_mu1_vs_mu0` (μ₁ off the zero, M = 5, background B), `expl_scan_M5_cld`
  and `_i34` (det and μ₁ on a μ grid around the zero, a fit of the zero).
- `*.cmd`, `*.rc`: the command and exit code of each run (`running` or a note where a run was stopped).
- `runrec.sh`, `job5.sh`, `wave.sh`, `queueA.sh`, `queueB.sh` (the launchers) and `dev_scripts/` (the exploratory and diagnosis
  scripts of the `dev_*` and `expl_*` runs; `sym_test_eps.py` is the first sympy derivation of the test equations, run at 15:41,
  before the design was saved at 15:44) are copies of the files in `~/out361/` and `~/out361/dev/`.
