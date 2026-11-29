# I180-mac-review: the coordinator's rerun of #180 on a second machine

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/180. Runs read: `I180-rpi5` (33cb4027).

- `rerun_checks.txt`: `conical_params.py --no-controls` at wip/i180-conical-params ebf31f4: 17 of 17 pass. The check lines equal the
  record's except one rounding-level number in `direct_n` (N residual at the start 7.0e-17 against 1.4e-17, bar 1e-10).
- `rerun_eta_table.csv`: the η_R table of the 980 pairs, byte-equal to `I180-rpi5/logs/eta_table.csv` (exact rationals, aarch64
  Linux against arm64 macOS).
- Not done here: an independent implementation of the certificate (#416), which AGENTS.md requires before the claim is relied on.
