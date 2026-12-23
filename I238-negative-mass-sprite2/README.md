# I238-negative-mass-sprite2: radial-mode counts of the RN-SV source of [BW22] and of the p <= 0 members of [BBS12], with their logs

Machine: sprite2 (a Fly sprite, 8 cores, slow; at most 4 processes under nice -n 10, OMP_NUM_THREADS=1).
Issue: https://github.com/nmoinvaz/negative-mass/issues/238

Code: `notes/black_universe/bounce_members.py` (imports `bounce.py` of #223, unchanged) in the worktree of main at ac89af8. Design: `notes/black_universe/bounce_members.md`
section 0, saved as `DESIGN.md` before the first run of record.

- `results/<id>_<R1|R2>[_low].json`: the count runs (`bounce_members.py count ID --res=R --stage=main|low --out=...`).
- `logs/`: stdout and exit status of every command (check, planted, controls, spectral, complex, report).

Contents (written after the runs):

- `DESIGN.md`: the design as saved before the first run of record (section 0.1-0.7 of `bounce_members.md`; amendments A1-A8 were added after and are in the note only).
- `results/`: 111 count JSONs (28 members x R1/R2 x main/low; the P0_q0.82 R2 main run was stopped after 51 minutes, so that file is absent) plus the amended member `P0_q0.82@d0.1` (R1 main, R1 low, R2 low).
  `results_fine_P0_q0.82d0.1_R1.json`, `..._R2.json`: the fine scans of the amended member (amendment A6). `complex_1.json`: C1.
- `logs/`: every command with its `exit status` line; `*.firstattempt.log` and `check.*attempt.log` are superseded first runs (amendment A4); `count_done.log` has one line per count run; `report.txt` is the table.
- `jobs*.txt`, `runjob.sh`, `locks/`: the job queue (four lanes of xargs over `runjob.sh`, a mkdir lock per job); `spec1` ... `spec5`: symlink directories used for the spectral runs.
