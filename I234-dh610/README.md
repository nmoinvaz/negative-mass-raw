# I234-dh610: an eigenvalue solver for sigma_0^2 and a quad-double star, raw output

Machine: dh610-fedora (Fedora, 20 cores, 62 GB), shared with choptuik-large-d and other projects; runner
negative-mass-dh610-i234-me2 (Claude Code, account claude-me2). Issue: https://github.com/nmoinvaz/negative-mass/issues/234
Code: worktree `~/Source/negative-mass-i234`, branch `wip/i234-sigma-eigen`, crate `phase2/radial/taylor_radial/`, design in
`phase2/radial/taylor_radial.md` section 12. Pushes: `git push origin HEAD:refs/heads/wip/i234-sigma-eigen`.
Written before the first run of record (`run_*`). Development runs are `dev_*`; amendments are numbered and dated at the end.

## What is held here

- `ckpt/`: the stars at alpha_0 = 2.0 and 3.0 written by the crate's `step ... ckpt=` (floats as the hex of their bits).
- `run_NN_<stage>.jsonl|log|err|rc|pid|load`: the stdout (JSON lines), the driver log, the crate's stderr, the exit code, the
  PID and the load at launch of each run of record, named by the stage.
- `dev_NN_*`: development runs, never quoted as results.
- `controls/`: the controls and their mutations (`--mutate=NAME`), one file per run.
- `graphs/`: scripts and SVGs of the series worth seeing.
- `commit.txt`: the commit of the code that ran.

## Criteria

The design, the predictions, the bars and the controls are section 12 of `taylor_radial.md`, committed before the runs of
record. #194's criteria and amendments (`I194-mac/README.md`) and #233's (`I233-dh610/README.md`) stand where this README does
not change them. Nothing is loosened after data; a control that fails on real data stops the work until the cause is known.

## Amendments

(none yet)
