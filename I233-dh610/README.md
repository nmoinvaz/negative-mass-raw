# I233-dh610: the end of the phantom family, the stall at alpha_c = 3.9935 and its end rows

Machine: dh610-fedora (Fedora, 20 cores, 62 GB), shared with choptuik-large-d and other projects; runner
negative-mass-dh610-i233-me2 (Claude Code, account claude-me2). Issue: https://github.com/nmoinvaz/negative-mass/issues/233
Code: worktree `~/Source/negative-mass-i233`, branch `wip/i233-phantom-end`, crate `phase2/radial/taylor_radial/`, design in
`phase2/radial/taylor_radial.md` section 11. Pushes: `git push origin HEAD:refs/heads/wip/i233-phantom-end`.
Written before the first run of record (`run_*`). Development runs are `dev_*`; amendments are numbered and dated at the end.
This is the crate's first run on Linux (#194 ran on a Mac, raw `I194-mac`).

## What is held here

- `ckpt/`: star checkpoints written by the crate (`ckpt_<alpha_c>.txt` at each target row, `last.ckpt` at the last accepted step).
  Floats are the hex of their bits, so a checkpoint restarts a star bit for bit.
- `run_NN_<stage>.jsonl|log|err|rc|pid|load`: the stdout (JSON lines), the driver log, the crate's stderr, the exit code, the
  PID and the load at launch of each run of record, named by the stage.
- `dev_NN_*`: development runs, never quoted as results.
- `controls/`: the control checks and their mutations (`--mutate=NAME`), one file per run.
- `graphs/`: scripts and SVGs of the series worth seeing.
- `commit.txt`: the commit of the code that ran.

## Criteria

The design, the predictions, the gates and the controls are section 11 of `taylor_radial.md`, committed before the runs of
record. #194's criteria and amendments (`I194-mac/README.md`) stand where this README does not change them. Nothing is
loosened after data; a control that fails on real data stops the work until the cause is known.

## Amendments

- A1 (2026-12-23, before any run of record). Section 11.2 said "4 x 31 coefficients"; a step holds 4 series of KMAX + 1 = 67
  double-doubles. Wording only; no criterion changes.
- A2 (2026-12-23, before K3's run of record). K3's independent integral was designed as mpmath at 50 digits from 40 r_t. At
  r_0 = 700 alone `mpmath.odefun` took 245 s on this machine under load, so 16000 is out of reach. K3 uses classical RK4 in
  double precision from 40 r_t, step 0.02, with a rerun at step 0.01 that must agree to 1e-9 relative (K3 fails otherwise). It
  shares no code with the crate. The pass criterion (crate against integral, relative 1e-4 at r_t = 400 and 900) is unchanged.
- A3 (2026-12-23, before any run of record). Section 11.8 named the layout control `cut_k`. The code names it `layout_off`: it
  forces rule 0 (r_cut extrapolated with k, kappa(r_cut) = k). Same check, same target.
- A4 (2026-12-23). `gate=star` implements 11.5. The grid of 11.7's dense rerun and `grid_lo=1` (positive log block from
  min(1e-7, 1e-3 thr) when 0.2 thr < 1e-7) are in the crate as written in 11.7.
- A5 (2026-12-23, during the base run). On this host the crate's default build ran one re-solve (from `ckpt_3.8.txt` to alpha_c
  3.8033, tail 40) in 325 s and the build with `RUSTFLAGS="-C target-cpu=native"` in 107 s (-67.1%), with the same 40 residual
  norms, omega, N, M in the printed digits (`res_default.jsonl`, `res_native.jsonl`, timing fields aside). Run 01 (default build)
  was stopped at alpha_c 3.803313 (229 solves, 58 refused, 13869 s of stepping) and continued by run 03 from the checkpoint of
  that step with the native build (`run_03_base_cont.sh`); the step size restarts at its default. Binaries: `taylor_radial.7f918bc`
  (default) and `taylor_radial.7f918bc.native`, both built from commit 7f918bc.
- A6 (2026-12-23, after E0 and before E3). E0 at the stall (run 03, alpha_c 3.99371291302, not 3.9935489: the first Linux
  difference, reported) gave ln P(r_t) = -694.90 under the base rule and 32 steps with P < 1e-292. E3 as written (tails to 160/k)
  reaches ln P(r_t) = -555 (arm a) and -421 (arm b) and could not test its prediction (the jump near -690). The tails are
  extended to 280/k (arm a) and 340/k (arm b), 11.3 of `taylor_radial.md` states the range; the prediction and its refutation
  condition are unchanged.

