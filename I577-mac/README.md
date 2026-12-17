# I577-mac: logs of the sourced scalar continuation, the SH and RR diagnoses and the re-read of E(<R_E) for #577

Machine: Mac (Apple silicon, macOS), Python `~/Source/negative-mass/.venv/bin/python`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/577

Code: branch `wip/i577-tail-checks` of nmoinvaz/negative-mass, `phase2/nonradial/energy577_sourced.py` (new).  It imports
`energy576_tail.py` and `energy557_*.py` unchanged.  Inputs read in place: `I557-rpi5/real/none/*.json` and `*.npz`
(#557's 21-mode records), `I557-rpi5/derive/current_none.pkl` (#557's rows and current), `I556-rpi5` (R1 records),
`I560-rpi5/needle/stars/snap/star_a1.{1000,3000}.npz` (snapshots) and `I576-mac/tail_none.json` (#576's tau_E).
This file was written before the runs of record; results are appended at the end, the sections above are not changed.

## Layout

```
logs/   one log per run, named <script>[_<mutation>].log, with the exit code on its last line
```

## Runs of record

1. `energy577_sourced.py --plant` (planted flat-space case, PM) nominal and `--mutate=nosource`.
2. `energy577_sourced.py` on the 21 modes, nominal and each mutation (nosource, zsign, noderiv, rcfar).  Checks and bars
   are declared in the script's docstring before the first star run.

## Disclosure (before the runs of record)

- A development look at one mode (130l2n2) compared #557's recorded sidebands with #554's exterior system integrated inward
  (scratch code, the same method as the script's `inward`): the data's alpha log-derivative at r_edge + 12 equals it to
  2.4e-6, the free Klein-Gordon one differs by 3.2e-3, and the carry's growing solution grows from 1e-12 at r_m.  This look
  shaped the design (the inward solution as the PI reference); no bar was set from it.
- The first plant run failed PM on the alpha-like tail (7.0e-5): its reference came from mpmath.quad on [R, R+20, R+60,
  inf], which depends on the split by that much (Gauss quadrature of the same closed form agrees with the code to 7e-13).
  The reference is now the closed form with exponential integrals; the bar (1e-8) is unchanged.

## Results of record (appended after the runs; the sections above are unchanged)

* `logs/energy577_sourced.log` (nominal, final code) and `sourced_none.json`: PM passes (closed form to 7e-13); SH against
  the sourced continuation holds at all 21 modes (max 1.2e-5, bar 1e-3); PI 3.8e-7; DX, RC (7.3e-11), RD (1.6e-10) pass;
  MZ fails at 130l2n4 (1.1e-6, bar 1e-6): the vacuum Zerilli metric leaves out the scalar's back-reaction, whose share of
  the metric rows there is 6.9e-5 (BR); the inward solution matches the recorded metric to 5e-9 (MI).  Exit 1.
* tau_E with the source changes by at most 1.3e-4 of itself (scalar block), 4.3e-3 with the cross terms; largest tau_E
  9.013e-6 (110l4n1).  110l2n3 re-read: ratio - 1 = +1.21959e-4 (stored -2.6477e-5), spread 1.6e-10; 130l4n4 +1.23863e-5.
* `logs/energy577_sourced_first.log`, `sourced_none_first.json`: the first nominal run, before the report columns BR and MI
  and the mutations keepcarry and rcend were added; every other number equals the final run's exactly.
  `work/` holds energy557_real.measure's rerun records (json, npz) of the 21 modes from that run.
* Mutations: nosource (PM, PI at 20 of 21, SH at the 10 modes of #576), zsign (MZ, PI, SH), noderiv (DX), keepcarry (RD
  1.5e-4), rcend (RC 3.1e-6 and 1.2e-8) exit 1; the plant with nosource exits 1.  rcfar, declared first for RD and RC,
  exits 0 (re-read unchanged to 1e-10 at r_edge + 20).  nosource, zsign, noderiv and rcfar ran on the first code version
  (no BR, MI, keepcarry, rcend); their checks are unchanged in the final code.
