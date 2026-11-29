# I388-mac-review: the coordinator's review of #388 (rerun and an own reading of the stored loci)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/388. Runs read: `I388-mac` (26a37ad0),
`I284-mac`.

## The check (declared before it is run)

- `rerun_analyze.txt`: `settled_mass_restart2.py analyze` (wip/i388-restart2 df8abb8) from `I388-mac` against the output of record.
- `ind388.py` imports nothing from the repository. From the stored loci (`runs/h<h>/grid/read/locus.npz` of #388 and
  `I284-mac/runs/h<h>/c0/read_grid/locus.npz` of #284), grid arm, h = 0.01 and 0.005:
  - S1: the speed dr/dτ at t = 40, 45, 50, 55 by its own least-squares quadratic in τ over t ± 1; within 2e-6 of the record's
    (1.5437e-3, 1.5561e-3, 1.5578e-3, 1.5521e-3 at h = 0.01; 1.5439e-3, 1.5564e-3, 1.5580e-3, 1.5542e-3 at 0.005);
  - S2: r_th at t = 40, 45, 50, 55 by linear interpolation, within 1e-6 of the record's (1.03434, 1.04192, 1.04953, 1.05714 at
    h = 0.005, printed to 1e-5, so the bar is 1e-5 there);
  - S3: max |r₂ − r₁| over the common t ≤ 36, by interpolating #284's locus onto #388's t, ≤ 1e-5 (the issue's test; record
    1.3e-7, 2.8e-7).
- Mutation `tau_t` (speed taken against t in place of τ): S1 fails at both h.

## Result (2026-11-29)

- `rerun_analyze.txt`: identical to the output of record; rc 1, T3:resolve the one failing check (51 checks).
- `ind388_run1.txt`: S1, S2, S3 pass at both h. Own speeds 1.5436e-3, 1.5561e-3, 1.5578e-3, 1.5521e-3 (h = 0.01) and 1.5439e-3,
  1.5563e-3, 1.5580e-3, 1.5543e-3 (0.005), within 1e-7 of the record's; max |r₂ − r₁| on t ≤ 36 is 1.28e-7 and 2.84e-7 (record
  1.3e-7, 2.8e-7). |odd| reaches 3e-4 at t = 59.0 (h = 0.01); at h = 0.005 it is 1.29e-4 at the locus's last slice, t = 59.32 (the
  reach of #284's rays), so that end is not seen, as #388 says.
- `ind388_mut_tau_t.txt`: the mutation fires (S1 fails at both h).
