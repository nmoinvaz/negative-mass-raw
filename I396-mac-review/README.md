# I396-mac-review: the coordinator's reruns of #396 and #412

Issues: https://github.com/nmoinvaz/negative-mass/issues/396 and /412. Runs read: `I396-mac` (3358dd77), `I412-mac` (561ef1b6).

- `rerun_396_analyze.txt`: `settled_mass_prompt_gap.py analyze` (wip/i396-edge-mass 02b71e0): 25 checks, 0 fail, identical to the output
  of record.
- `rerun_412_analyze.txt`: `settled_mass_prompt_gain412.py analyze --raw=<raw root>`: 17 checks, Z3b failing as declared, identical to the
  output of record.
