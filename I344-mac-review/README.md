# I344-mac-review: the coordinator's review of #344 (rerun and independent reading)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/344. Runs read: `I344-mac` (0d1f4480) and the
stored runs it reads.

- `rerun_analyze.txt`: `settled_mass_eps_below.py analyze --part=record` at wip/i344-eps-below 8ac8f0e. Identical to the output of
  record apart from the date and the run time (249 s against 807 s); rc 1, the same 50 outcome failures of 82 checks.
- `ind344_from_I344.py` (a copy of `I344-mac/ind344.py`): its reader is mine from `I323-mac-review/ind323.py`, unchanged (the diff
  touches only the output parsing, the ε list and a guard on departures outside the rows). It imports nothing from the repository.
  Run on my rerun's output (`ind344_on_rerun.txt`, `--eps=1e-3,3e-4,1e-4`): K1, K2, K3 pass at 3.62e-6, 2.89e-6 and 4.89e-8 (bar
  5e-6), as in the runner's log. The two readers' gap (≤ 3.6e-6) is 15 to 500 times smaller than the misses the issue reports
  (X3 3.4e-4 to 4.1e-4; Y up to 2.0e-3 at 1e-4).
