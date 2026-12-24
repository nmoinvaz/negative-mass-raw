# I280-negative-mass-sprite2: logs of the H1 derivation checks (sympy, planted wedge solver, #230's stored runs re-read)

Machine: sprite2 (Fly sprite, 8 cores, Linux 6.12, slow), at most 4 processes, `nice -n 10`. Issue: https://github.com/nmoinvaz/negative-mass/issues/280.
Worktree `~/w280` (main at e651896); `notes/wormhole_evolution/h1_amplitude.py` reads #230's raw folders `I230-dh610` and `I213-dh610` read-only
(`throat_scaling.py`, `expansion.py`, `dn.py` imported unchanged). Python `~/venv/bin/python`.

The design (planted cases, controls, bars, mutations) was saved as `DESIGN_v1.md` at 2026-12-24T09:24:30Z (`DESIGN.saved_at`), before the first run of the new script. `DESIGN.md` is that text plus addendum 1, saved at 2026-12-24T09:47:58Z (`DESIGN.addendum1_saved_at`), before the run of record; one number in the addendum was corrected after saving (PL2's worst, 1.7e-10 to 1.2e-10).
The only run before it is the unchanged reproduction `logs/repro_analyze.log` (`throat_scaling.py analyze`, exit 1, the same four checks fail as in #230's output).

```
I280-negative-mass-sprite2/
├── README.md
├── DESIGN_v1.md, DESIGN.saved_at    the design as saved before any run of the new script
├── DESIGN.md, DESIGN.addendum1_saved_at   the design plus addendum 1 (computed mutation effects), saved before the run of record
├── logs/                            the run of record (record_all, record_derive, record_plant, record_analyze), mut/rec_<name>.log (12 mutation records), repro_analyze.log (#230's analyze, unchanged)
├── dev/                             development runs (derive, plant, analyze, the mutation sweeps incl. the two superseded ones), kept
└── diag/                            SS1 diagnostic: three throat_scaling.py job runs (D = 6, b = -0.03 and +0.1), diag_ss1.py, logs
```

`mac_review/`: the coordinator's rerun of `h1_amplitude.py all` (22 of 24, SS1 and JTC fail as recorded) and of `--mutate=no_2pi` on the Mac; see `notes/wormhole_evolution/h1_amplitude.md`, Coordinator's review. `DESIGN*.md` and the `saved_at` stamps are the sprite's design files.
