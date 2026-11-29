# I379-mac-review: the coordinator's reruns of #315 and #379 (Ω₇ computed and Ω₇ derived)

Machine: the coordinator's Mac. Issues: https://github.com/nmoinvaz/negative-mass/issues/315 and /379. Runs read: `I315-mac`
(ee2baa41), `I379-mac` (877d2471).

- #315 (`order9.py`, wip/i315-omega7 a04a7a3), from the stored grids: `rerun_315_run_05.log` (values, remainder: 15 of 15) and
  `rerun_315_run_07.log` (closed7: 2 of 2) equal the record's check lines; `rerun_315_run_06a.log` (the PSLQ in F1 … F7, F7m at
  d = 560, 453 s) equals run_06a, and its `rel_a.json` equals the stored one (jq -S). `rerun_315_run_01.log` has 10 of the record's
  11 checks (TBL needs `--check=README.md`, not passed here). The two 3.5 h grids were not rerun.
- #379 (`omega7_g9.py`, wip/i379-g9 f242c6c): `rerun_379_run01.log` (`sym rules stageA cf rd4 reduce`): 41 checks with the record's
  three failures (SB, RD6, C0) and every line equal. `rerun_379_stepF.log`: step F on this rerun's log against #315's `omega7.md`:
  37 of 37 and 13 of 13 coefficients equal, ζ(5, 3) coefficient −413696 = −2¹²·101; `--mutate=md_coeff` fires.
- Independence: #315's grids (quadrature of the order-9 matching integral) and #379's reduction share only the order equations and
  the lower Ω's. Both rest on #378's table only through #379; that table's independent review is #413.
