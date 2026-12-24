You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w239 (a checkout of nmoinvaz/negative-mass main at 229b849); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath, numba 0.68.1). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 45 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out239/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out239/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Find the floor that departs from the c = −1.5 black universe whatever A is (#217)

**What.** Find what departs from #217's c = −1.5 black universe at a fixed time, whatever A is. The floor sits at |A − A*| ≈ 3e-8 to 2e-8, with T ≈ 15 to 20, and T rises 1.7 to 2.0 per halving of h, about h^1.3.

**Why.** From #217's recommended task 2 (`notes/black_universe/evolution.md`). The member cannot be followed past this floor in double precision, so every "late time" statement there is limited to T ≲ 16 to 20. The seed is neither h² nor roundoff alone, and its cause is not found. #227 asks the same question for #40's Ellis threshold.

**Acceptance (each can fail).** A run in extended precision, or with data perturbed at a declared level, moves the floor as a stated hypothesis predicts. Alternatively the floor is attributed to a named term, with a mutation that moves it.

**Files.** `notes/black_universe/` (new script, output, a section in `evolution.md`'s follow-ups), and a raw folder.

**Depends on.** #217. Related: #227.




Notes for this run:
- #217 (closed) is the source: `notes/black_universe/evolution.md` in full (the answer, "What was measured", the c = −1.5 results, and recommended task 2, "The c = −1.5 floor"), `evolution_design.md` (the design and the coordinator's rulings), and the code `evolve.py` (kernel with the potential term, data, extraction, finders, bisection, fits, checks) with `evolve_potential.py` and `../wormhole_evolution/dn.py`. Its raw folder is at ~/raw239/r/I217-mac (runs, post, dev, README); #212's at ~/raw239/r/I212-rpi5; #232's (the c = −1 horizon sector) at ~/raw239/r/I232-mac.
- #227 (closed) answered the same question for #40's Ellis threshold: there the floor was the double run's roundoff, shown by a binary128 bisection on an aarch64 machine (long double = binary128); the double p*ₕ sat 1.7e-14 above the binary128 one. This sprite is x86_64, so `np.longdouble` is 80-bit and numba does not support it. The c = −1.5 floor sits at |A − A*| ≈ 2e-8 to 3e-8 and moves with h (T rises 1.7 to 2.0 per halving, about h^1.3), far above that roundoff level, so do not assume #227's answer.
- Start by reproducing one stored floor from ~/raw239/r/I217-mac with `evolve.py` unchanged (the planted case of this run), and run `evolve.py check` and one of its mutations once.
- Then write the hypotheses, each with the floor's predicted response, before any run of record. At least: (H1) roundoff (data perturbed at declared relative levels such as 1e-15, 1e-13, 1e-11 should move the floor only once the perturbation exceeds the seed, and the floor's sign pattern should change with a reordered but equal arithmetic); (H2) truncation injected during the evolution at a non-smooth or special point (the corner of the two rays, the edge of the domain, the member's data at the throat or the horizon), with the h exponent it predicts and a mutation that moves it; (H3) a second, slower growing or marginal mode that the one-parameter family A cannot tune (the departure at the floor then has its own rate and shape, unlike the mode's). Add others if the code suggests them.
- Test them in double precision through `evolve.py`'s kernel at h = 0.01, 0.005 and, if time allows, 0.0025, c = −1.5, X = 50 as #217. The issue's acceptance is met when the floor moves as one hypothesis predicts, or when it is attributed to a named term with a mutation that moves it. If none holds, report what was ruled out and with what margin.
- Do not change `evolve.py`, `evolve_potential.py` or `dn.py`; import them. A new kernel variant (for a mutation or a smoothed term) goes in your script.
- #240 (the family-independence of the slope at c = −1.5) runs on another sprite at the same time; not this task.
- Files you may write: new `notes/black_universe/evolve_floor.md` (your note; the design is its opening section), `notes/black_universe/evolve_floor.py` and its `notes/black_universe/evolve_floor_output.txt`; one pointer line at the end of recommended task 2 in `notes/black_universe/evolution.md`. Nothing else. The raw folder is ~/out239/raw/I239-negative-mass-sprite1/ (README first: `# I239-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/239); the coordinator moves it.
