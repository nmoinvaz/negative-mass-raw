You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w240 (a checkout of nmoinvaz/negative-mass main at 229b849); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath, numba 0.68.1). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 45 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out240/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out240/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Test #217's lifetime slope with a decayed pulse and the analytic mode at c = −1.5 and −1

**What.** Test whether #217's lifetime slope depends on the family at c = −1.5 and c = −1 with two more families:
1. a pulse whose own response has decayed before the departure is measured;
2. the growing mode built by the analytic route, from #212's Y(ρ) and its gauge transformation to data on the rays.

**Why.** From #217's recommended tasks 3 and 4. #217's mode family gives 1/W at c = −0.3 and −1.5. The one-sided pulse gives the same slope at c = −0.3, but 43 % below at c = −1.5, where its first trapped cell lags the departure by an A-dependent delay. The extracted mode shares the code that it tests; the analytic mode would not.

**Acceptance (each can fail).**
- Each family has A*ₕ at second order.
- Its slope is within 5 % of the mode family's at two h (1 % for the analytic mode).
- A √2 time-unit mutation fails the comparison.

**Files.** `notes/black_universe/` and a raw folder.

**Depends on.** #217, #212.




Notes for this run:
- **Scope: c = −1.5 only.** #232 (closed) showed that #217's lifetime law at c = −1 is the horizon sector: it grows at κ, and #212's master equation has no growing mode there, so there is no "analytic mode" at c = −1 to build. #250 (open) covers c = −1. Say this in your design.
- #217 (closed) is the source: `notes/black_universe/evolution.md` in full (the answer, "What was measured", the family O results at c = −1.5, the fits, and recommended tasks 3 and 4), `evolution_design.md` (the design and the coordinator's rulings), and the code `evolve.py` (kernel, data, extraction of δ̂, the departure Y and its fate, bisection, series, fits; family O is `family_run` with the one-sided pulse) with `evolve_potential.py` and `../wormhole_evolution/dn.py`. #212's master equation and its Y(ρ) are `notes/black_universe/stability.py` and README (the first half, #212). Raw folders: ~/raw240/r/I217-mac (runs, post, README), ~/raw240/r/I212-rpi5, ~/raw240/r/I232-mac.
- Start by reproducing one stored c = −1.5 mode-family result from ~/raw240/r/I217-mac with `evolve.py` unchanged (A*ₕ at h = 0.01 and its slope, the planted case of this run), and run `evolve.py check` and one of its mutations once.
- Family 1, the decayed pulse: a one-sided pulse placed so that its own response has decayed before the departure is measured (say how "decayed" is measured and fix it in the design), or the pulse's departure read by the same Y₀ as the mode family. #217's family O at c = −1.5 gave a slope 43 % below 1/W because its first trapped cell lags the departure by an A-dependent delay; the fate and the time must not depend on that finder.
- Family 2, the analytic mode: #212's Y(ρ) at c = −1.5 on the whole static region, the gauge transformation to data on the two rays in the kernel's gauge (δf = 0 on the rays, as #217's recommended task 4 says), checked symbolically where it is algebra, and used as member + A × (that data). It shares no code with #217's extracted δ̂, which is the point.
- Fix the fit windows, the resolutions (h = 0.01, 0.005, and 0.0025 if time allows; at least two) and the pass rules in the design before any run of record: A*ₕ at second order for each family, slope within 5 % of the mode family's at two h (1 % for the analytic mode), and the √2 time-unit mutation failing the comparison.
- Do not change `evolve.py`, `evolve_potential.py`, `dn.py` or `stability.py`; import them. New data builders go in your script.
- #239 (the c = −1.5 floor) runs on another sprite at the same time; not this task. Its floor (|A − A*| ≈ 2e-8 to 3e-8) limits your window as it did #217's.
- Files you may write: new `notes/black_universe/evolve_families.md` (your note; the design is its opening section), `notes/black_universe/evolve_families.py` and its `notes/black_universe/evolve_families_output.txt`; one pointer line at the end of recommended task 4 in `notes/black_universe/evolution.md`. Nothing else. The raw folder is ~/out240/raw/I240-negative-mass-sprite2/ (README first: `# I240-negative-mass-sprite2: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/240); the coordinator moves it.
