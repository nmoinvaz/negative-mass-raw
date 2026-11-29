# I387-mac-review: the coordinator's review of #387 (rerun and independent reading)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/387

- `rerun_analyze.txt`: `settled_mass_restart_chain.py analyze --raw=.../I387-mac` at a98d21e; identical to the output of record except
  the run time; rc 1 with the same 7 PRED failures.
- `rerun_tables.txt`: `settled_mass_restart_chain_tables.py --raw=.../I387-mac`; identical to the stored tables.
- `ind387.py`: own reading of the stored members (`pair.npz`, `series.npz`), importing none of the project's code. t_dep by its own
  crossing of |odd| = 1e-3 r, r_th there, a plateau of its own (mean of M where F ≥ 1e4, wider than #41's last 1.0 in x⁺), the slope.
  It shares the stored arrays and #267's reference numbers. `ind387_run1.txt`: t_dep and r_th equal the record at all 18 members;
  the wider plateau sits 1.2e-5 to 2.3e-5 above #41's, uniformly (3 of 18 beyond the 2e-5 bar set for it, an estimator difference);
  slope 0.2329 at both h, as recorded. `ind387_mut_low_F.txt`: the mutation (window from F ≥ 1) fires at 18 of 18.
