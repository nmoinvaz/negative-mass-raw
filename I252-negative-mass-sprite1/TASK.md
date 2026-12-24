You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w252 (a checkout of nmoinvaz/negative-mass main at 2ebc467); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out252/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out252/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Test multisolver's locate on weak singularities under rounding noise

**What.** Test `locate` on noise-only and weak-singularity series whose noise is multiplicative on a dressed series, c_k(1 + δξ_k), the walkers' rounding noise. Use 100 seeds per lane and sweep the amplitudes.

**Why.** From #206's recommended task 2. #206's noise is additive and white. The series #207 will hand to `locate` carry rounding noise, which the sweep does not cover.

**Acceptance (each can fail).**
- Counts of resolved, right and confidently wrong results in each cell.
- At most 1 confidently wrong per 100 resolved.
- A wrong-location control that fails.

**Files.** A multisolver clone and a pull request, or a test-only addition; a note under `notes/warp/`; a raw folder.

**Depends on.** #206 (PR #28 merged). Related: #207, #251.




Notes for this run:
- Sources, read in full before the design: `notes/warp/singularity_locator.md` (criteria 1 to 6, the suite) and `notes/warp/singularity_locator_206.md` (#206: §5 noise-only and entire series, §6 weak singularities W1, W2, W3 and the `weak_sweep`, §9, §10 the commands, the coordinator's review); multisolver's `src/locate.rs` and `tests/locate.rs` in the clone at ~/lib252/multisolver (main e55701a, already built with `cargo build --release --tests`). #206's raw folder is at ~/raw252/r/I206-mac.
- Start by reproducing #206: `cargo test --release --test locate -- --nocapture` and `cargo test --release --test locate weak_sweep -- --ignored --nocapture --test-threads 1` in the clone, compared with §6's tables.
- The new series: c_k(1 + δ ξ_k), with c_k the dressed series of each of #206's weak singularities and noise-only and entire cases, ξ_k standard normal from a stated seeded generator, and δ a stated grid of amplitudes from about the lane's unit roundoff up to where the walkers' rounding would plausibly reach (say why). 100 seeds per cell, f64, double-double and quad-double. Define "resolved", "right" and "confidently wrong" exactly as #206 did, before the runs.
- The wrong-location control: a planted case whose true singularity is known and a mutation that moves `locate`'s answer (for example a shifted s or a flipped sign in the series) must fail the count check.
- Do not change `src/locate.rs`: #251 changes `locate` on another machine at the same time. Put the new tests in a new file `tests/locate_rounding.rs` (marked `#[ignore]` where a sweep is slow, as #206's are), so the two changes do not conflict. Do not commit in the clone. At the end write the clone's change as one patch: `cd ~/lib252/multisolver && git add -N tests/locate_rounding.rs && git diff > ~/out252/multisolver_locate_rounding.diff`. The coordinator opens the pull request.
- Files you may write in the negative-mass worktree: new `notes/warp/locate_rounding.md` (your note; the design is its opening section) and `notes/warp/locate_rounding_output.txt` (the assembled counts); one pointer line at the end of `singularity_locator_206.md` §9 ("What was not done"). Nothing else. The raw folder is ~/out252/raw/I252-negative-mass-sprite1/ (README first: `# I252-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/252); the coordinator moves it.
- Cost: plan the sweep from one pilot cell first; at most 4 processes, `nice -n 10`.
