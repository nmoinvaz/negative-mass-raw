You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w244 (a checkout of nmoinvaz/negative-mass main at 449b659); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out244/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out244/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Evolve an M-AdS wormhole along its growing radial mode

**What.** Evolve an M-AdS wormhole along its growing radial mode with #217's double-null kernel and potential, at c = 0.5 and 3. Use data member + A·mode for A on both sides of A*, and fit the lifetime against ln|A − A*|.

**Why.** From #218's recommended task 3. Each M-AdS member has exactly one growing radial mode (W = 1.7098 at c = 0.5, `notes/black_universe/polar.md` §4). If the member acts as a critical solution, the lifetime follows (1/W) ln(1/|A − A*|), as #217 found for the black universes at c = −0.3 and −1.5. The AdS end needs a boundary in the double-null grid, which #217's members did not.

**Acceptance (each can fail).**
- The static member stays static to the truncation error with the AdS boundary condition.
- A*ₕ at second order.
- The slope equals 1/W within a stated fit error at two resolutions.
- A control with the mode's sign flipped does not separate the outcomes.

**Files.** `notes/black_universe/` and a raw folder.

**Depends on.** #217, #218. Related: #232 (the c = −1 question in the same code).




Notes for this run:
- Sources: #217's kernel and potential (`notes/black_universe/evolve.py`, `evolve_potential.py`, `../wormhole_evolution/dn.py`; findings in `evolution.md`), #240's families (`evolve_families.md`, `.py`: the analytic mode route, the decayed-pulse reading, the planted series PL/PX and the √2 `time_unit` mutation), and #218's M-AdS radial modes (`polar.md` §2 the Dirichlet condition at the AdS end, β = 0 with Y → α + βρ; §4 the table, W = 1.7097870029 at c = 0.5 and 5.2037281506 at c = 3; `polar.py`, raw ~/raw244/r/I218-dh610). Import them unchanged; do not modify them.
- Start by reproducing one stored #218 M-AdS W (c = 0.5) through `polar.py` unchanged, and one #217 job through `evolve.py` unchanged (as #240 did: `evolve.py job --c=-1.5 --h=0.01`, compared with the stored summary in your design, not bit for bit across machines; #240 found E0 is not portable).
- The new part is the AdS end. Derive, before writing code, where the AdS boundary lies in the double-null coordinates (a timelike line at finite tortoise coordinate, A ~ 2cρ² as ρ → −∞), the boundary condition on the scalar and the metric functions there that matches #218's Dirichlet condition, and how the grid treats it (reflection at the boundary line). Check the boundary on the static member first: acceptance item 1, with the truncation error falling at second order over three h.
- Phases. Phase 1: the boundary, the static member at c = 0.5 and 3, a planted case for the boundary (for example a free test-scalar wave reflected off the boundary in the fixed member, against its exact reflection), and the mode's data (#240's analytic route from #218's Y(ρ), or a stated other route). Phase 2: A*ₕ at second order and the lifetime slope against 1/W at two h, at c = 0.5 first, then c = 3. If phase 1 is not finished in about 2.5 hours, stop, report what holds and what does not, and leave phase 2 for a follow-up.
- The issue's last criterion ("a control with the mode's sign flipped does not separate the outcomes") cannot fail as worded: flipping the mode's sign maps A − A* to −(A − A*), which swaps the two outcomes rather than removing them. State in the design what that control can detect, run it once, and add #240's √2 `time_unit` mutation, which must fail the slope comparison.
- Define the two outcomes (collapse and expansion) on the M-AdS side by a stated rule before the runs, with a planted check that the rule classifies a known case.
- Files you may write: new `notes/black_universe/evolve_mads.md` (your note; the design is its opening section), `notes/black_universe/evolve_mads.py` and its `notes/black_universe/evolve_mads_output.txt`; one pointer line at the end of `evolution.md`'s "What this does not show". Nothing else. The raw folder is ~/out244/raw/I244-negative-mass-sprite1/ (README first: `# I244-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/244); the coordinator moves it.
