# I290-negative-mass-sprite1: second-sheet scan of the Ellis resolvent, D = 4 and 5, and the planted c/l^4 pole (#290)

Machine: Fly sprite `negative-mass-sprite1` (8 cores, slow), nice 10, at most 4 processes, one thread each. Issue: https://github.com/nmoinvaz/negative-mass/issues/290
Driver `notes/wormhole_evolution/second_sheet.py` (worktree ~/w290 at main 368db92, uncommitted; sha256 prefix b8878ee5d98c is printed in the header of every log), note `second_sheet.md`.

- `DESIGN.md`: the design section of the note, saved (13:33:46 UTC, 2026-12-24) before any run of record.
- `dev/`: development logs (stage runs, the mutation runs `dev/mut/` that set the declared effects, `dev/killed/` for runs stopped or replaced, the scratch scripts that found the planted pole and the bars).
- `runs/`: the runs of record, one log and one `.rc` per command; `runs/mut/`: the controls on the final code.
- `runall.sh`: the commands (`record`, then the controls).
- `runs/*.log`, `runs/*.rc`: six commands of record (53 checks, all pass); `runs/mut/`: the 19 controls on the final code, each exit 1 with the declared failing set. `mutall.sh` runs them after `runall.sh record`.
- `code/`: copies of `second_sheet.py` (sha256 prefix b8878ee5d98c), the note and the output file as of the end of the task; `dev/mut/killed/`: runs stopped or replaced (stale REF3, `no_split` before P4 was fixed, `x1_ray`, `x1_parity`).

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: D = 4 even, D = 5 odd, the sheet and planted checks, and `--mutate=first_sheet` at D = 4 even). See `notes/wormhole_evolution/second_sheet.md`, Coordinator's review.
