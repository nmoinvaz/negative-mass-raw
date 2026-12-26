# I362-negative-mass-sprite1: the even-sector and complex zeros of #34's D = infinity inner Stokes problem

Machine: Fly sprite `sprite1` (8 cores, Linux, slow; at most 4 of my processes, `nice -n 10`, `OMP_NUM_THREADS=1`), runner for the
coordinator. Issue: https://github.com/nmoinvaz/negative-mass/issues/362

Worktree `~/w362` (nmoinvaz/negative-mass main at 600c447): new files `notes/wormhole_next/mu_inf_sectors.py`,
`mu_inf_sectors.md`, `mu_inf_sectors_output.txt`. #34's `mu_inf_stokes.py` is imported unchanged. choptuik-large-d is imported
read-only from `~/cld360` (4a0f3829b), `CLD_CLONE=~/cld360`. Refined backgrounds: `~/raw362/r/I34-mac/bg_M{3,5}_run01.json`
(`RAW34=~/raw362/r/I34-mac`). Python: `~/venv/bin/python`, `PYTHONDONTWRITEBYTECODE=1`.

Every run is `runrec.sh NAME CMD...`: `NAME.cmd` the command, `NAME.log` stdout, `NAME.err` stderr, `NAME.rc` the exit code, and
`NAME.t` the wall seconds. Nothing is overwritten (a name in use gets a numeric suffix). Names: `pilot_*` timing and noise
pilots, `dev_*` development runs that compute the mutations' effects, `run_*` the runs of record.

`DESIGN.md` (copy of the design section of `mu_inf_sectors.md`) is saved here before any run of record.
