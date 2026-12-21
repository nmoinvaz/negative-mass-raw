# I112-rpi5: phantom family continued past ω = 1 as quasi-bound stars

Machine: rpi5 (Raspberry Pi 5, 4 cores, aarch64, 8 GB), one process at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/112

Code: `phase2/radial/` of nmoinvaz/negative-mass on branch `wip/i112-quasi-bound` (base main 5197043). Python 3.14.10 from
`negative-mass-venv314`. Run from `phase2/radial/`, with `$R` this folder. Inputs are `../negative-mass-raw/I10-rpi5/`
(`follow.jsonl`, `follow_ckpt.npz`, `snap/`, `stop.json`).

The design is in `phase2/radial/RESULTS.md` section 7, "Past ω = 1: the quasi-bound continuation (design, #112)".
The results are in the same file, "Past ω = 1: results (#112)". Code for the runs: the pilot ran from 326894f, the follow
from 7302b12, the controls, the selftest and the P2 rerun from 51188c4 (the later commits change only the P2 reference's
secant and the K1 target list, neither on the path of `follow`).

| file | what |
|---|---|
| `launch_I112_pilot.sh`, `launch_I112_follow.sh`, `launch_I112_controls.sh`, `launch_I112_rerun.sh` | the detached launchers: pilot (60 stars), follow (to alpha_c 12), controls then selftest, the first 5 stars again from 51188c4 |
| `run/pilot.jsonl`, `.log`, `.rc`, `pilot_ckpt.npz` | the pilot: 60 stars from the last star of #10 (alpha_c 4.0184 to 4.535) |
| `run/follow.jsonl`, `.log`, `.rc`, `follow_ckpt.npz` | the follow: 747 stars to alpha_c 12 (stop: alpha-stop) |
| `run/rows_all.jsonl` | the pilot's rows and the follow's rows with its stop record, concatenated (807 rows); input of `check` and `phantom_quasi_summary.py` |
| `run/check_all.log` | `phantom_quasi.py check` on `rows_all.jsonl` against #10's `follow.jsonl`: C1 to C4 and B2' PASS |
| `run/controls_record.log`, `.rc`, `controls_P1_P2_P3_K1X_K1_K2_K3_K4_K5.json` | the controls of record (all pass) |
| `run/controls_refs.json` | the cached references of the controls (keyed by toy and matched on D to 1e-12) |
| `run/selftest_record.log`, `.rc`, `controls_*__mut_*.json` | every control under every mutation: each must fire |
| `run/p2_fresh/` | P2 with no cached reference (113 s): the four cases and the INFO case |
| `run/run2_old_script/` | the first controls run (P2 FAIL), the second (K1 FAIL at alpha_c 1.3) and the aborted selftest, kept; see RESULTS.md discrepancies |
| `run/mutations/` | `check` under `bump`, `eps`, `fold`, and `omega` (a 1% shift of omega in the leak, 3 stars) |
| `run/rerun_final_code/` | the first 5 stars beyond omega = 1 again from 51188c4 and the field-by-field comparison with the pilot |
| `phantom_quasi_graph.py`, `data_graphs.py` (vendored, unchanged), `phantom_quasi.svg`, `phantom_quasi_graph_table.txt` | the figure of RESULTS.md section 7 and its table (`python3 phantom_quasi_graph.py`) |
