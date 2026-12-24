You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w250 (a checkout of nmoinvaz/negative-mass main at 0580c6f); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out250/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out250/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim, with the comment that adds to it:

# Run #217's lifetime law at c = −1 along a family without the horizon sector and one with it tuned

**What.** #217's lifetime law at c = −1 along two families:
- member + A × (class R data: waves on an unperturbed horizon, c₂ = 0);
- a family with c₂ tuned.

**Why.** From #232's recommended task 3. #217's control at c = −1 found slope 1/κ because its family lies in the horizon sector (c₂ ≠ 0). The control as #212 worded it should hold for c₂ = 0, above the truncation seed.

**Acceptance (each can fail).**
- Class R: no divergent lifetime to t = 30 at h = 0.005 and 0.0025, with the seed falling by 4 per halving.
- Along the tuned family the slope is 1/κ within a stated fit error at two h.

**Files.** `notes/black_universe/` and a raw folder.

**Depends on.** #217, #232.


**Added from #248** (recommended task 4). c₂ is now a datum, as a functional of slice data (`horizon_sector.py`, `c2_from_slice`). Run the family along class R (c₂ = 0, data supported away from the horizon crossing) and along a family with c₂ tuned, and read the lifetime law with c₂ measured on each member. **Depends on.** #248 (closed).



Notes for this run:
- Sources, read in full before the design: `notes/black_universe/linear.md` and `linear.py` (#232: class R, the corner-constant classes, the horizon sector, c₂, the truncation seed and its L5 check, recommended task 3), `horizon_sector.md` and `horizon_sector.py` (#248: c₂ as a functional of slice data, `c2_from_slice`), `evolution.md` and `evolve.py` (#217: the lifetime law, its c = −1 control with slope 1/κ), and #240's `evolve_families.md` and `.py` (the decayed-pulse reading, the planted series PL/PX/PS and the √2 `time_unit` mutation). Raw folders at ~/raw250/r: I217-mac, I232-mac, I248-dh610, I240-negative-mass-sprite2. Import the scripts unchanged; do not modify them.
- Start by reproducing one stored #217 job at c = −1 through `evolve.py` unchanged (compare with the stored summary, not bit for bit across machines: #240 found E0 is not portable), and #248's `c2_from_slice` on one stored slice.
- Build class R data as #232 defined it (a right-ray pulse, data supported away from the horizon crossing), measure c₂ on each member with `c2_from_slice`, and show c₂ = 0 to the truncation seed, falling by 4 per halving of h, before reading any lifetime.
- The tuned family: say before the runs how c₂ is tuned (a stated one-parameter family with c₂ ≠ 0 and its value), and read the slope against 1/κ, as #217's control did, at two h with the fit error stated.
- Classify "divergent lifetime" by a rule fixed in the design, with a planted case (#240's planted series) through the same code.
- Files you may write: new `notes/black_universe/evolve_classr.md` (your note; the design is its opening section), `notes/black_universe/evolve_classr.py` and its `notes/black_universe/evolve_classr_output.txt`; one pointer line at the end of `linear.md`'s recommended task 3. Nothing else. The raw folder is ~/out250/raw/I250-negative-mass-sprite1/ (README first: `# I250-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/250); the coordinator moves it.
