# I374-mac-review: the coordinator's reruns of #349, #376 and #374 (conical closure near η = 0 and along the members)

Machine: the coordinator's Mac. Issues: https://github.com/nmoinvaz/negative-mass/issues/349, /376, /374. Runs read: `I349-mac`
(091d6a04), `I376-rpi5` (77a266e5), `I374-mac` (3093a3f7).

- `rerun_349_checks.txt`: `conical_closure_eta0.py --no-controls` (wip/i374-conical-degeneration, which carries #349's a8099d6):
  11 of 11 pass; the check lines equal the output of record (timings aside).
- `rerun_376_checks.txt`: `conical_closure_eta0_ind.py --no-controls` (wip/i376-product-eta0 91583a9) on the Mac: 13 of 13 pass;
  the check lines equal rpi5's output of record. #376 is #349's independent check: it shares the metric, the normalization and N,
  not #349's `pair`, `EB`, series class or Taylor recursion.
- `rerun_374_checks.txt`: `conical_degeneration.py --no-controls --records=` run 02's two record files, with the crate built in the
  review worktree (`rerun_374_crate_build.log`; the crate is unchanged from main): 13 of 14 pass, `members_C` fails on the same 2
  end labels; the check lines equal `record/run_checks_03.log`. The two routes of #374 (scipy flow, the crate's double-double
  states) share N and the member starts.
