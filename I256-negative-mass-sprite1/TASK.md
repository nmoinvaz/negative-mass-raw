You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w256 (a checkout of nmoinvaz/negative-mass main at b74aa23); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 30 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out256/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out256/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# PR to multishoot: cap a plane step at the jet source's limit

**What.** Add `JetSource::limit(&self, x0, dir) -> f64` to multishoot's `plane`, with a default of infinity, and have `Plane::advance` cap each step at it. `table::TableJets::limit` (#192) returns the table step's headroom, so a plane step can never reach past the width at which the stored series converged.

**Why.** #192's design (raw `I192-mac/design.md` §4) found that with the default `fraction` 0.3 the plane stepper's steps reach past the table's converged width: in dd 6 of 90 steps (up to 1.03 w), in qd 22 of 95 (up to 1.13 w). The bars still pass, by a factor of about 1e3 in dd, but at fraction 0.7 the log-volume bar fails in dd. Without a cap, the table's safety depends on choosing `fraction` for the consumer's longest step, which is the class of bug #186 found (J's table steps past J's radius, errors up to 560%).

**Acceptance (each can fail).**
- PH of #192 at fractions 0.3, 0.5, 0.7 and 1.0: no step past w with the limit, and the bars of #192's C4 pass at all four.
- A control `NoLimit` (the cap ignored) reproduces #192's reach table and fails the bar at 0.7 in dd.
- Callers that do not override `limit` give the same bits as now (every existing `plane` test's digest unchanged).
- A pull request to multishoot, posted on this issue, following its CLAUDE.md (planted truth first, a control per check, fmt, clippy, bitwise across backends; say which were not run).

**How.** Work in a clone `~/Source/negative-mass-i<N>-libs/multishoot` on a branch `feat/jet-limit`, on top of #192's branch or after it merges. Never use `~/Source/multishoot`. Never merge the PR or publish a release.

**Related.** #192 (design §4, Option L), #189 (the plane stepper), #186.

**Depends on.** #192.


A comment on the issue (coordinator, 2026-11-28): multishoot#79 (the table module) is merged into multishoot main. Work from a clone of main.



Notes for this run:
- This is a library task. The clone is ~/lib256/multishoot, on branch feat/jet-limit from main 46fe659, already built with `cargo build --release --tests --features mutate`. Follow its CLAUDE.md in full (planted truth, a control per check behind `mutate` or a test that asserts the failure, fmt at width 120, clippy with `--all-targets --features mutate -D warnings` and once with `portable,mutate`, bitwise across backends). This sprite is x86_64: run the default build, `--features portable` and `RUSTFLAGS="-C target-feature=+avx2,+fma"`; aarch64 is not available here, so say so and the coordinator runs it.
- Sources, read in full before the design: `src/plane.rs` (`JetSource`, `Plane::advance`, the step planner), `src/table.rs` (`TableJets`, `fraction`, the module doc on the consumer's reach), `tests/table.rs` (C4 = PH, its bars, `off_plane`), `tests/plane.rs`, and #192's design at ~/raw256/r/I192-mac/design.md §4 (the reach table and Option L, which is this issue).
- First reproduce #192's reach table from PH at fractions 0.3, 0.5, 0.7, 1.0 in f64, dd and qd on main (count of plane steps past w and the largest reach / w), and compare with design.md §4's table. That table was computed in decimal arithmetic; report the lane results beside it.
- Design, before changing `src/`: write it as the opening section of `~/out256/NOTE.md`. It covers the method's signature and default, where `advance` applies the cap (and how it interacts with the plan's own step and the end of the path), what `TableJets::limit` returns at a point inside a table step and at its edge, the control `NoLimit`, and the pass rules. "Same bits as now" means every existing test passes unchanged, and a new test records a digest of the plane after PH at fraction 0.3 without the limit (a source that does not override it), equal on main and on the branch.
- If a step capped at the limit could become zero or tiny (a point at the very edge of a table step), say what happens and test it.
- Write in the clone only; do not commit. At the end: `cd ~/lib256/multishoot && git add -N . && git diff > ~/out256/multishoot_jet_limit.diff`, and write a draft pull-request body in `~/out256/PR.md` (title `feat(plane): cap a plane step at the jet source's limit`, an opening paragraph, one bullet per change, the checks run and not run; no test plan section, and no mention of any tool or model).
- Commit messages are the coordinator's. Suggest one or more in `~/out256/COMMITS.md` in the repository's style (`plane: ...`, `table: ...`, 1–3 sentence body).
- The raw folder is ~/out256/raw/I256-negative-mass-sprite1/ (README first: `# I256-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/256), holding the logs of each cargo command with its exit code. Do not write in ~/w256; it is there only to read.
- Cost: at most 4 processes, `nice -n 10`. qd tests can be slow; time one before running the set.
