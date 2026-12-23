You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: push nothing and post nothing. Your worktree is ~/w229, a clone of nmoinvaz/multishoot at main 46fe659. Read its CLAUDE.md first and follow it (code style, comments, tests, commit style); also read AGENTS.md in ~/negative-mass (a checkout of nmoinvaz/negative-mass main) for how checks are made: every check can fail (a control that removes or breaks the change and is watched failing), discrepancies reported and not quietly fixed. Rust is on PATH (cargo, rustc). Use at most 4 build or test jobs (`cargo test -j 4`, `CARGO_BUILD_JOBS=4`), under nice -n 10. This machine is slow: keep each run under about 20 minutes, and run only the tests that cover what you change plus the digest tests. Stop at 3 hours of work. Do not name AI tools or models in any file, commit or report.

Work on a local branch `fix/implicit-in-step-crossings` in ~/w229, in commits that each build on the last and each hold one logical change, titled in multishoot's style (read `git log --oneline -30`: `component: lowercase imperative summary`, at most 72 characters, no issue number, a body of 1 to 3 sentences). Commit locally only. The coordinator copies the branch to GitHub and opens the pull request. Change nothing outside ~/w229 except ~/out229.

Before writing code, write the design as ~/out229/DESIGN.md: how several sign changes of A0 inside one step are detected (and what it costs on a step with none), how the scale is carried through `a0 / a1`, when `located: false` is returned, the controls, and which existing tests and digests may change and why.

End by writing ~/out229/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, the branch's commits (`git log --oneline main..`), what failed or disagrees, a draft pull-request title and body (an opening paragraph, then one bullet per change, no test plan), and recommended follow-ups.

The issue, verbatim (nmoinvaz/negative-mass#229):

# PR to multishoot: several crossings in one step, and the zero estimate at the ends of the f64 range

**What.** A pull request to multishoot, after multishoot#73 is merged:
1. detect several sign changes of A0 inside one step of the implicit walk;
2. carry the scale through the quotient `a0 / a1` in the zero estimate, and return `located: false` where a bracket's end signs cannot be established at the ends of the f64 range.

**Why.** From #219's closing comment (recommended tasks 1 and 2).
- N = z(z − (x² − 1)), walked from x = −2 to 2, reports no crossing at x = −1 and 1, because both sign changes fall inside one step (round 1 and round 2).
- CodeRabbit's open thread on `src/implicit.rs:1260` (answered as out of scope in #219): for a restart with scale 2^100 and pivot 2^-1000, the zero estimate is 2^-1000 off in absolute terms.
- Two answered threads: the quotient overflows when the coefficients are more than 2^1000 apart.

**Acceptance (each can fail).**
- The N = z(z − (x² − 1)) walk reports both crossings in f64, dd and qd, with a control that removes the in-step detection and makes it miss them.
- The cases in `negative-mass-raw/I219-mac` `r2_round5_*` and the 2^-1000 restart either give the estimate to the lane's precision or give no estimate; neither gives a wrong one.
- The f64, dd, qd and od digests of #219 (5513db7) are unchanged, or each change is explained.

**Files.** A clone in `~/Source/negative-mass-i<N>-libs/multishoot`, a branch and a PR there; a raw folder.

**Depends on.** #219 (multishoot#73 merged).


---
Comment:
Unblocked: multishoot#73 is merged by rebase (multishoot main 2827f0a, 10:38 UTC). Not released; a release is the owner's call, and this issue does not need one. The open thread on `src/implicit.rs:1260` stays open on the merged PR, answered, and is part (2) here.


Notes for this run:
- Premise check, first: multishoot main still documents the limit (`src/implicit.rs`, near line 772: "the sign changes of A0 between step starts, in order (a step across two zeros is not seen)"). Since #219, main gained commits that may already cover part of item 2, notably a3e403e "implicit: keep the zero estimate finite where its intermediates overflow" and bf2b1d8 "implicit: hold the next step's scale to 2^1023". Read them, and the CodeRabbit thread the issue names (it was on `src/implicit.rs:1260` at multishoot#73's head, before the rebase merge; the code has moved since). Say in the report what part of item 2 main already does, and do only what is still missing.
- #219's raw folder is checked out at ~/raw219/I219-mac (README.md first; the `r2_round5_*` logs and the `*digest*` logs). 5513db7 was multishoot#73's head before its rebase merge into main (2827f0a); the digests it reports are those of `digest_f64`, `digest_dd`, `digest_qd` and `digest_od` in `tests/implicit.rs`. Report each digest before and after your change, and explain any that changes.
- The planted case: N = z(z − (x² − 1)), walked from x = −2 to 2, must report crossings at x = −1 and x = 1 in f64, dd and qd. Its control removes the in-step detection and must miss them (the test fails under the control, as multishoot's existing mutation-style controls do; follow their form).
- The 2^-1000 restart (scale 2^100, pivot 2^-1000) and the round-5 cases either give the estimate to the lane's precision or `located: false`, never a wrong estimate; each gets a test.
- Files: only in ~/w229 (src/, tests/, docs/ if multishoot documents the walk there). Raw: ~/out229/raw/I229-negative-mass-sprite2/ (README first: `# I229-negative-mass-sprite2: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/229), with the test and digest logs; the coordinator moves it.
