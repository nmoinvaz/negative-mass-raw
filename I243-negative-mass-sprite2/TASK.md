You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w243 (a checkout of nmoinvaz/negative-mass main at 449b659); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out243/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out243/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Count the polar modes of the M-AdS wormholes

**What.** Count the polar ℓ = 1 and ℓ = 2 modes of the M-AdS wormholes (c > 0), with a gravitational Dirichlet condition at the AdS end.

**Why.** From #218's recommended task 2. #218 and [BKZ12] treat only the radial M-AdS mode: one growing mode at each of 12 values, c = 1e-4 … 10 (`notes/black_universe/polar.md` §4).

**Acceptance (each can fail).** The limit c → 0⁺ reproduces #218's Ellis polar QNMs (planted cases P2 and P3). The counts at two resolutions agree. A control changes the count.

**Files.** `notes/black_universe/` and a raw folder.

**Depends on.** #218.




Notes for this run:
- #218 (closed) is the source: `notes/black_universe/polar.md` in full (§1 the linearization of the polar ℓ ≥ 1 system, §2 boundary conditions including the M-AdS end for the radial mode, §3 method, checks and planted cases P2, P3 and P5, §4 the counts and the controls, §7, the coordinator's review) and `notes/black_universe/polar.py` with `polar_derive.py` and `polar_output.txt`. Its raw folder is at ~/raw243/r/I218-dh610; #212's at ~/raw243/r/I212-rpi5.
- Start by reproducing one stored #218 result through `polar.py` unchanged: the M-AdS radial mode at one c (P5's W² at c = 1e-3) and one Ellis polar QNM of P2 or P3. Run `polar.py planted` and one of its controls once.
- The new part is the polar ℓ = 1 and ℓ = 2 problem at the M-AdS wormholes (c > 0): derive the gravitational Dirichlet condition at the AdS end (A ~ 2cρ² as ρ → −∞) for the polar system, symbolically (sympy) as #218's §2 did for the radial one, and state what it removes and what it keeps. Use #218's polar system and shooting by import or a new mode in a new script; do not change `polar.py`'s stored behavior.
- Counts: shooting at R1 and R2 on real W over a stated range (#218 used [0.01, 8] for the polar modes, [0.01, 24] for the M-AdS radial ones), #218's spectral check S6, and for any complex eigenvalue S6 finds, refinement by complex shooting as #223's C1 did. A full complex-plane count is #242's method (running on another sprite at the same time); not this task.
- Members: at least the 12 values of c = 1e-4 … 10 of #218's radial M-AdS table, both ℓ. The limit c → 0⁺ must approach #218's Ellis polar QNMs (the issue's planted case); say how close at c = 1e-4 and 1e-3.
- A control must change the count (for example the AdS boundary condition flipped, or #218's `L_sign`), run once, and fire.
- Files you may write: new `notes/black_universe/polar_mads.md` (your note; the design is its opening section), `notes/black_universe/polar_mads.py` and its `notes/black_universe/polar_mads_output.txt`; one pointer line at the end of `polar.md` §4 ("The counts"). Nothing else; #242 adds its pointer at the end of §7. The raw folder is ~/out243/raw/I243-negative-mass-sprite2/ (README first: `# I243-negative-mass-sprite2: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/243); the coordinator moves it.
