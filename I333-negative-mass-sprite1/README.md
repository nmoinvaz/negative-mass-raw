# I333-negative-mass-sprite1: blind prediction of a route at leverage above 1 in the seventeen-point design by V3X, V3 and #343's and #295's triples (D = 4, δ = 1e-8)

Machine: a Fly sprite (8 cores, Linux 6.12, slow), `~/venv/bin/python` (numba), `nice -n 10`, `OMP_NUM_THREADS=1`, at most 4 processes.
Issue: https://github.com/nmoinvaz/negative-mass/issues/333

The design (predictors, route rule, bars, planted cases, mutations, stop conditions) is the first section of `notes/wormhole_evolution/settled_mass_route7.md`
and is saved as `DESIGN.md` (written before any run). `FROZEN.json` follows it, before the route is selected and before any member is evolved.
Layout: `runs/<tag>/h<h>/{pstar,chain,member,logs}` the runs of the route; `dev/` selection, planted, development part and mutation logs; `scripts/` the job files and runners.
Status words as in AGENTS.md: every number is numerical evidence.

## Contents and results (written after the runs)

- `DESIGN.md`, `FROZEN.json`, `ROUTE.json`: copies (mtimes kept) of the design section (18:54), the five frozen predictors (18:59) and the selected route (19:00). sha256: DESIGN.md 368d7da2…, FROZEN.json c45b52f6…, ROUTE.json 1315c306….
- `dev/`: `planted_1.log`, `freeze.1.log`, `select.1.log` (stopped on a bug in the JSON write; no file written), `select.2.log`, `select_mut_sel_design14.log`, `ana_dev1.log` to `ana_dev3.log` (the development part on the stored Y route), `mut_a/` (superseded first pass), `mut_b/` (the 27 mutations whose effects were declared), `mut_b_effects.txt`.
- `brackets.1.log`, `jobs_*.txt`, `pilot_U3_h0.005.log`, `rec_lane*.log`, `rn_lane*.log`: the runs. `runs/<tag>/h<h>/{pstar,chain,member,logs}` the six runs of the route (route (2.5, 0.25), B = 0.0407, 0.08452, 0.1105),
  `runs_rep/`, `runs_rep2/` #305's X2 at h = 0.005 twice on this machine (`rep_selfcmp.log`: bit-identical; `rep_vs_I305.log`: differs from #305's stored run), `runs_rn/runs/` the second realization.
- `analyze_record.1.log` to `analyze_record.4.log`: the analyses of the record (1 and 2 before the second-realization block was added to the post hoc part, 3 after, 4 on the final script: the record of the note); `mut/`: the 27 mutations at the record (26 match, `swap_triples` differs).
- `scripts/`: `make_jobs7.py`, `make_jobs_rn7.py`, `run_one7.sh`, `run_jobs7.sh`, `run_muts7.sh`, `collect_muts7.py`, `cmp_rep.py`. `pids.txt`: the PIDs started by this agent.
- Order: planted 18:58, freeze 18:59, select 19:00, brackets 19:01, pilot 19:02 to 19:05, the other five runs 19:05 to 19:09:30, analysis of record 19:10 onward.
- Result: V3X, V3, ALL24, P15 hold at all three members (largest 3.4e-5, 1.6e-5, 5.9e-5, 1.8e-5); ALL23 misses U3 by +7.19e-5. The route's leverage in the seventeen-point design is 0.045, 0.129, 0.386 (no stored candidate reaches 1.0). See the note.
