# I254-negative-mass-sprite2: the asymmetric static Ellis member as data in #39's double-null code, tuned with a pulse, and its e-fold on the throat locus (D = 4, 5)

Machine: negative-mass-sprite2 (a Fly sprite: Linux 6.12.119-fly, 8 cores, Python 3.14.4, numpy 2.5.4, scipy 1.18.1, numba 0.68.1). Issue: https://github.com/nmoinvaz/negative-mass/issues/254
(from #225's recommended task 2). Worktree `~/w254`, main a84d308, uncommitted (the coordinator commits). At most 4 processes (four lanes), `nice -n 10`, `OMP_NUM_THREADS=1`.

Code: `notes/wormhole_evolution/static_member.py` (sha256 at the time this README was written: f6deddd9b32038f39af9f54799759ec09d8b643c7be9a4ebefd644d00347a8e8; the note
`static_member.md` has the design as its opening section, saved as `DESIGN.md` here at the same time). `dn.py`, `checks.py`, `threshold.py`, `throat_locus.py`, `ellis_efold.py`
are imported unchanged. **This README and DESIGN.md were written after the development runs in `dev/` and before every run of record.**

```
I254-negative-mass-sprite2/
├── README.md, DESIGN.md
├── scripts/lane.sh          one lane: static_member.py job NAME K ROOT, one after the other
├── dev/                     the development runs, kept as they were (dev*.py, logs, pickles, mutation outputs, rec/ = the coarse development record)
└── runs/<case>_h<h>/        run_NNN.npz (the locus series of each bisection step: A, fate, t, r, l, f, tau, s, v), log.jsonl, tune.json (the bracket and the history)
    logs/lane_<L>.{log,rc}   the lanes
    analysis/                analyze output, plain and with each --mutate=
```

Jobs (case, h): D4g05, D4g048 at h = 0.02, 0.01, 0.005; D5a at 0.00707, 0.00354, 0.00177; PS4 at 0.01, 0.005; PS5 at 0.00354, 0.00177; PG4, PV4 at 0.02, 0.01. Every job is 30 or so evolutions
(bisection of the one-sided ghost pulse A from (−0.01, 0.01) to hi − lo ≤ 1e-10). Criteria: `CRIT` and `MUTATIONS` in the code and the design section, unchanged by any run of record.
Status words: every e-fold and slope is *numerical evidence*; the closed form's field equations are *checked symbolically* (EC). No sentence says a result is new.

## Rulings and notes

- Task brief from the coordinator (no GitHub access: nothing committed, pushed or posted). "Memory only reported" applies; none was stopped.
- Development found, before this README: the window's upper bound of 3e-3 gave a 0.1 % higher 1/λ for the widest pairs; it was lowered to 1e-3 (design, "Development runs", item 2).
- The jobs of the coarse development record (h = 0.02, 0.01 at D = 4; 0.00707, 0.00354 at D = 5) are repeated in the record; the runs are deterministic and are compared with the development ones in the report.

## After the runs

- One code change after this README: `analyze` prints A* of each job (display only; `job_result` stores `pstar`). The analysis was rerun with it; no criterion, window or bar changed. sha256 of `static_member.py` at the end is in the report.
- Runs of record: 17 jobs, all exit 0, 65 CPU-min, 22 min wall (03:36 to 03:58 UTC, 2026-12-24); the jobs of the coarse development record give the same A* brackets bit for bit.
- `analysis/`: `checks_record.txt`, `analyze_record.txt` (both exit 0) and the mutated runs (`checks_<m>.txt`, `analyze_<m>.txt`, exit 1 each, `rcs.txt`, `rcs_analyze.txt`).
