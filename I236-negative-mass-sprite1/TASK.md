You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w236 (a checkout of nmoinvaz/negative-mass main at ac89af8); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out236/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out236/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Count #223's throat-member modes in the complex plane, and check its weak modes by a second method

**What.** Two checks of #223's throat members by methods it did not use:
1. **An argument-principle count of growing modes in the complex W plane.** Cover the sourced black bounce S on a grid m ∈ [0.05, 0.45], and B1 near the horizon–throat crossing (q = 0.74 … 0.78). Locate where the two real roots at m = 0.1 merge into the complex pair at m = 0.2.
2. **An independent method for the weak modes** below W ≈ 0.02 at throat members (B3 q = 0.03 … 0.09, B2 q = 0.1, S m = 0.6): mapped finite differences with Richardson extrapolation, or a Sturm-type count of the continuation problem.

**Why.** From #223's closing comment (recommended tasks 1 and 2). Complex pairs were searched only near spectral eigenvalues. The independent spectral count S6 was not met at 14 of 55 members, and the weak throat modes rest on R1 and R2 of one shooting method.

In the coordinator's review, a finite-difference eigenvalue check reproduced the real modes with W ≥ 0.005 at five members without a throat. A 5 % change of V̂ moved or added modes near W ≈ 0.005 (negative-mass-raw `I223-mac-review`).

**Acceptance (each can fail).**
- A planted case with a known count through the argument-principle code; the counts at two resolutions agree with the spectral count where both apply.
- The merger value of m located to 1e-3.
- The weak rates within 1e-3 of the shooting at two grids. A planted weakly bound state goes through the throat code, and a control loses the mode.

**Files.** `notes/black_universe/` (new script, output, a README section), and a raw folder.

**Depends on.** #223.



Notes for this run:
- #223 (closed) is the source: `notes/black_universe/README.md` from "# Sourced black bounce and magnetic black universes (#223)" to its end (§3 method, §4 counts, §5 the weak mode, §6 S9, §7 the complex pairs, §8 checks, §9, and the coordinator's review), and `notes/black_universe/bounce.py` with `bounce_output.txt`. Its raw folders are checked out at ~/raw236/I223-rpi5 and ~/raw236/I223-mac-review (the review's finite-difference check and the 5 % V̂ perturbation).
- Reuse `bounce.py` for the background, the potential V̂ and the shooting reference, by import; do not change it. The argument-principle count and the weak-mode method are your own code in a new script `notes/black_universe/bounce_complex.py`; the weak-mode method must share none of the shooting's integration (say exactly what it shares: the background and V̂).
- Argument principle: count zeros of the shooting determinant (or of the spectral characteristic function) inside closed contours of the complex W plane by the winding of its phase, with step halving until the winding is an integer to a stated margin; a planted function with a known number of zeros (and a known complex pair) goes through the same code first. Where the count and #223's spectral count S6 both apply, compare them.
- The merger of the two real roots at m = 0.1 into the complex pair at m = 0.2 (S, sourced black bounce): bisect in m to 1e-3, from the discriminant of the pair or from the count changing between real-axis and off-axis contours.
- Weak modes below W ≈ 0.02 (B3 q = 0.03, 0.06, 0.09; B2 q = 0.1; S m = 0.6): mapped finite differences with Richardson extrapolation at two grids (or a Sturm-type count), each rate against #223's shooting to 1e-3; a planted weakly bound state goes through the throat code, and a control that removes the mode (for example a wrong far-boundary condition) loses it.
- #238 (other members of the same sources) runs on another machine at the same time; not this task. #249 (open) asks a different horizon condition at c = −1 only; if a member here has a horizon at ρ_h = 0, say so and do not count it.
- Files you may write: new `notes/black_universe/bounce_complex.md` (your note; the design is its opening section), `notes/black_universe/bounce_complex.py` and its `notes/black_universe/bounce_complex_output.txt`; one pointer line at the end of `notes/black_universe/README.md` §7 ("The complex pairs"). Nothing else. The raw folder is ~/out236/raw/I236-negative-mass-sprite1/ (README first: `# I236-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/236); the coordinator moves it.
