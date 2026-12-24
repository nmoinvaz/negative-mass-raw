# I244-negative-mass-sprite1: the AdS boundary on #217's double-null kernel and the growing radial mode of the M-AdS wormhole (phase 1)

Machine: negative-mass-sprite1 (a Fly sprite, x86-64 Linux, 8 cores, run with at most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/244 . Code: `notes/black_universe/evolve_mads.py`, note `evolve_mads.md`, output of record `evolve_mads_output.txt`
(worktree `~/w244`, main at 449b659, nothing committed here).

Contents

- `DESIGN.md` : the design (planted cases, controls, mutations, grids, pass rules), saved at 01:58:57 UTC on 2026-12-24, before the first run of record (the last line says when).
- `repro/` : the two reproductions run first, with the code unchanged: `polar_mads_c0.5_R2.json` (`polar.py mads 0.5 --res=R2`, W = 1.7097870028547713, equal to the stored value, 158 s) and
  `evolve_c-1.5_h0.01/` (`evolve.py job --c=-1.5 --h=0.01`, lo = −7.041130273137242e-07, 99 s); logs `*.log`, last line `rc=`.
- `runs/` : the runs of record, with the final `evolve_mads.py`: `check.log` (`evolve_mads.py check`; 14 of 18 pass, rc 1),
  `mut_rb_off.log`, `mut_bc_f_sign.log`, `mut_bc_phi_sign.log`, `mut_bc_dirichlet.log` (the mutated checks, rc 1), `variants.log` (the closures table, rc 0), `spectrum_*.log` (the linear spectrum of the one-row map:
  c = 0 (m = 384), 0.1, 0.5 (outflow, lmax 3 and 4), 3; `spectrum_c0.5_m256.log` is the first version with a reflecting right end and is superseded), `planted_family_c0.5.log` (#277's script, unchanged, at c = 0.5),
  `cprofile.log`, `relaxed_conformal_rb.log`, `b4_vs_time.log`, `c3_early_strip.log` (diagnostics printed by the dev scripts of the same names), and `check_first.log`, `check_second.log` (earlier full runs, superseded:
  13 of 17 and 14 of 18 checks pass, the same verdicts on the common checks).
- `dev/` : the development scripts and logs (they were run before the design; the code they exercised is `evolve_mads_v1_tworay.py`, `evolve_mads_v2_before_cleanup.py` and the final `evolve_mads.py`):
  `dev_wb.py` (cutoff problem, 1D), `dev_static*.py` (static member), `dev_seed*.py`, `dev_e5*.py` (growth of the seed), `dev_bc*.py` (one boundary step on exact nodes), `dev_b2*.py` (AdS reflection),
  `dev_resp.py` (linear response), `dev_con*.py` (constraint), `dev_shape.py`, `dev_slice.py`, `dev_prof1d.py` (profiles against the 1D eigenfunction), `dev_plain*.py` (the unchanged kernel without a boundary).
  The logs of those runs were printed to the terminal; the numbers quoted in the note's Sec. D6 come from them and from `variants.log`.

Settings: c = 0.5, rho_b = −6 (m = 512, 1024, 2048); c = 3, rho_b = −3 (m = 1024, 2048, 4096); h = sqrt2 |l_b| / m.

The final `evolve_mads.py` has md5 6f497236c72d49e7479efa230ff5af6e. `check.log`, `variants.log` and the four `mut_*.log` were run with it; the `spectrum_*.log` and the diagnostics `b4_vs_time.log`, `cprofile.log`,
`relaxed_conformal_rb.log`, `c3_early_strip.log` were run with earlier versions whose functions they use are unchanged in the final file (the `spectrum` command gained only a guard on the profile print).
