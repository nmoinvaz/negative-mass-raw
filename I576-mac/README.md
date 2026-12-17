# I576-mac: logs of the closing of #570's gaps in #569 (scalar tail fraction, a > w, three mutations, star mirror rerun)

Machine: Mac (Apple silicon, macOS), Python `~/Source/negative-mass/.venv/bin/python`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/576

Code: branch `wip/i576-energy-gaps` of nmoinvaz/negative-mass, `phase2/nonradial/energy576_tail.py` (new) and
`energy569_identity.py`, `energy569_toy.py`, `energy569_star_mirror.py`.  Inputs read in place: `I557-rpi5/real/none/*.json`
and `*.npz` (#557's 21-mode records) and `I560-rpi5/needle/stars/snap/star_a1.{1000,3000}.npz` (the two snapshots).
This file was written before the runs of record; results are appended at the end, the sections above are not changed.

## Layout

```
logs/   one log per run, named <script>[_<mutation>].log, with the exit code on its last line
```

## Runs of record

1. `energy569_star_mirror.py --snap=DIR` nominal and `--mutate=offset`, compared with the stored
   `energy569_star_mirror_output.txt` (acceptance: exit 0 and the same numbers).
2. `energy569_identity.py` nominal and every mutation, including the new ones (lowreg for C2; massflip and wone for the
   snapshot check of a > 1 and omega < 1).
3. `energy569_toy.py` nominal and every mutation, including the new ones (stripE for T0, fluxJ for T1).
4. `energy576_tail.py`: planted toy first, then the 21 modes; nominal and each mutation.  Checks and bars are declared in
   the script's docstring before the first run on star data.

## Disclosure

The first star run of energy576_tail.py (`logs/energy576_tail_first.log`) failed RR at 110l2n3, 130l4n4 and SH at 10 modes.
To find the causes, report-only diagnostics were added (the CP metric-source share and the per-sideband IN energies) and
the `--dev` profiles of three failing modes were printed (`logs/energy576_tail_dev_*.log`).  No bar or rule was changed;
the tau_E values of the second run equal the first.

## Results of record (appended after the runs; the sections above are unchanged)

* energy569_star_mirror.py: nominal exit 0, offset exit 1; both print the stored energy569_star_mirror_output.txt digit for
  digit (only the timings differ).
* energy569_identity.py: nominal exit 0 (C1 to C6; C6: M -0.9504, -6.5015, omega 0.4313, 0.4328, min a beyond the edge
  1.0157, 1.0861); kinE, dropNr, twoq, epsign, mirror, noGflip, lowreg, massflip, wone exit 1.  Without the snapshots C6
  is reported as not run (`logs/energy569_identity_nosnap.log`).
* energy569_toy.py: nominal exit 0; kinsign, mirror, noclosed, stripE (T0 9.9e-3), fluxJ (T1 9.9e-3) exit 1.
* energy576_tail.py: TP passes (toy tau equal to the closed form to 2e-11); tau_E <= 9.0e-6 at all 21 modes; largest
  |ratio - 1| 7.929e-3 with and without the tail.  RR fails at 110l2n3 (3.1e-6) and 130l4n4 (1.2e-8): the faster sideband's
  energy between r_c and R_E is the outward carry's roundoff-grown solution (1.45e-4 and 2.1e-7 of E).  SH fails at 10 of 21
  (at most 3.2e-3, bar 1e-3), probably the metric source in the scalar rows that the free continuation omits.  Exit 1, as
  these two checks fail.  kappa (TP), flat and swap (SH at 21 of 21), noderiv (DF at 21 of 21) exit 1.
* Files added beside `logs/`: `work/` holds energy557_real.measure's rerun records (json, npz) of the 21 modes written by
  energy576_tail.py's nominal run; `tail_<mutation>.json` holds energy576_tail.py's per-mode results (none = nominal).
