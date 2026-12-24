You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w254 (a checkout of nmoinvaz/negative-mass main at a84d308); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath, numba 0.68.1). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 45 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out254/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out254/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Evolve the asymmetric static Ellis member and measure its e-fold on the throat locus

**What.** Build the asymmetric static Ellis member (r_th, s_th) as characteristic data in #39's double-null code. Evolve it at D = 4 (γ₁ = 0.5 and 0.048) and at D = 5, tune it with a pulse, and measure the growth rate λ on the throat locus.

**Why.** From #225's recommended task 2. It plants #151's T(γ₁) r_th in the evolution (#39's task 1). It also gives T(γ₁) at D = 5, where #225's CMP1 sits at −1.9 % and only the symmetric r_th/W was available.

**Acceptance (each can fail).**
- The static member stays static at second order.
- λ is within 1 % of T(γ₁) r_th at D = 4 (γ₁ = 0.5: 0.758357 r_th).
- At D = 5, λ at two h agree within 0.5 %.

**Files.** `notes/wormhole_evolution/` and a raw folder.

**Depends on.** #225.




Notes for this run:
- Sources, read in full before the design: `notes/wormhole_evolution/throat_locus.md` (#225: the locus, its proper time τ, the member table, `fit_asym`, `ggs_closed`, recommended task 2, the coordinator's review), `throat_locus.py`, `dn.py` (#39's double-null code: `ellis_rays`, `_pulse`, the kernel), `notes/ellis_efold.md` and `ellis_efold.py` (#151, #163: T(γ₁), its time unit, the method), and `settled_mass_b.py` around `member_rows` (lines ~230–300: a profile of GGS09a's static member on the rays, reused read-only). #225's raw folder is at ~/raw254/r/I225-dh610 (README, scripts, runs) and its review at ~/raw254/r/I225-mac-review.
- **Which quantity.** #225 compared the e-fold time 1/λ, in the locus's proper time, with T(γ₁) r_th (0.8478 against 0.8472). The issue's "λ within 1 % of T(γ₁) r_th" means that comparison: 1/λ in τ against T(γ₁) r_th, with T from `ellis_efold.py` at the member's γ₁ (0.758357 at γ₁ = 1/2). Say in the design how τ and r_th are read, the same way as #225.
- **The data.** At D = 4 build the static member on the initial rays from `ggs_closed` (the lapse f = −2 ln N, r and φ of GGS09a's family, mapped to dn's gauge) at γ₁ = 0.5 and at #225's stall member γ₁ = 0.048 (`settled_mass_b.C225`). At D = 5 there is no closed form in the repository: solve the static equations for the asymmetric member in dn's variables, and plant that solver at D = 4 against `ggs_closed` (agreement to a stated bar) before using it at D = 5. Pick the D = 5 member's asymmetry near #225's D = 5 s_th (0.12 to 0.17) and say why.
- **Static at second order** means that the departure from the member at fixed t, before the unstable mode dominates, falls by 4 per halving of h at three h. Name the window in the design.
- **Tuning.** A one-sided pulse of amplitude A, bisected for the longest-lived evolution (`threshold.py`'s bisection, read-only), as #225 did. Read 1/λ on the locus over a window fixed in the design, at two h at least, with the spread over h and over |A − A*| as the error bar (say what it is).
- **Controls, each with a mutation that fires:** the D = 4 static solver against `ggs_closed`; a planted member with a known e-fold through the same reader (#225's planted series PB–PL are a model); a time-unit mutation (τ replaced by coordinate t, or r_th by 2 r_th) that must move 1/λ off T(γ₁) r_th by more than the bar.
- Files you may write in the negative-mass worktree: new `notes/wormhole_evolution/static_member.md` (your note; the design is its opening section), `static_member.py`, `static_member_output.txt`; one pointer line at the end of `throat_locus.md`'s recommended task 2 ("*Done in #254:* ..."). Nothing else. The raw folder is ~/out254/raw/I254-negative-mass-sprite2/ (README first: `# I254-negative-mass-sprite2: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/254); the coordinator moves it.
- Cost: #225's whole set took about 275 CPU-min. Time one D = 5 evolution at the finest h as the pilot, then estimate the total. If it is above about 2 h of wall time on 4 processes, write the estimate in your report and run the D = 4 part plus the D = 5 part at the two coarsest h that the static test allows. At most 4 processes, `nice -n 10`.
