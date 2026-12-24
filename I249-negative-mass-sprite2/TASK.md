You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w249 (a checkout of nmoinvaz/negative-mass main at 0580c6f); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data with the controls and pass criteria written down first, a control that fires on real data stops the work until the cause is known and no threshold is loosened, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes and write results line by line as they finish. Stop at 3 hours of work. Do not name AI tools or models in any file. Run Python with PYTHONDONTWRITEBYTECODE=1.

Write the design first (the planted cases, controls with their mutations, grids and pass rules) as the opening section of your new note, before any run of record, and save a copy as ~/out249/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out249/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups. The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim, with the two comments that add to it:

# Recount the black-universe radial modes with a horizon condition that admits every regular branch

**What.** Recount the radial modes with a horizon condition that admits every branch where Y is regular, at three sets of members:
1. #212's 20 black universes with `stability.py`;
2. #223's c = −1 member at zero charge with `bounce.py`;
3. the 1D equation of #232 with its static term M(x) added as a source (#232's task 5).

**Why.** From #232's recommended tasks 1, 2 and 5. #212's condition u = Y/ρ → 0 sets Y = 0 on the horizon, which at c = −1 (ρ_h = 0) removes the branch ρ^{1−W/A₁}. That branch is smooth at W = κ, as #232 found and the coordinator's review checked.

**Acceptance (each can fail).**
- The 19 members with c ≠ −1 unchanged to 1e-9.
- At c = −1 the regular solution at W = κ with Y ∼ ρ^{1/2} is found, and no other root on [0.01, 8].
- #223's zero-charge member gives the same, with its rate against κ.
- With M(x) as a source, the 1D equation reproduces #232's corner-constant classes, with Y to 2e-3 of its maximum.
- A wrong-exponent mutation fires.

**Files.** `notes/black_universe/` and a raw folder.

**Depends on.** #232, #212, #223.


**Added from #248** (recommended task 2, `notes/black_universe/horizon_sector.md`). At c = −1 the W = κ solution Y ∝ V G(Π) is regular across the bifurcation surface and into the interior, and its coefficient c₂ = ∂_V δr on the horizon is free in regular Cauchy data. Admit it in the recount, and give c₂ for the eigenfunction from #248's slice functional. The c ≠ −1 members are unchanged. **Depends on.** #248 (closed).

**Added from #262** (recommended task 2). At W = κ the Kruskal-regular solutions at c = −1 form a two-dimensional space {Y_ref + βY_b}, and the outgoing one is Y_∞ = Y_ref − Y_b/I₀ (I₀ = 1.01490361, `notes/black_universe/cminus1_mode.md`). The recount should use the outgoing condition there, and give Y_∞ by quadrature of Y_ref against the shooting solution to 1e-20. **Depends on.** #262.

(A third added comment, #269's second-order response, has been moved to #670 and is not part of this task.)



Notes for this run:
- Sources, read in full before the design: `notes/black_universe/README.md` §1 (#212: `stability.py`, its horizon condition u = Y/ρ → 0, the counts and the "Update from #223" and "Update from #248" paragraphs), the #223 section of the same README and `bounce.py`, `linear.md` and `linear.py` (#232: the 1D equation, the corner-constant classes A0, A1R, A1L, the c = −1 section and recommended task 5), `horizon_sector.md` (#248: c₂ = ∂_V δr and the slice functional), `cminus1_mode.md` (#262: Y_ref, Y_b, I₀ = 1.0149036099284089, the outgoing Y_∞). Raw folders are at ~/raw249/r: I212-rpi5, I223-rpi5, I232-mac, I248-dh610, I262-mac. Import the scripts unchanged; do not modify them.
- Start by reproducing one stored #212 root (c = −0.3) through `stability.py` unchanged, #262's I₀ to its stored digits, and `linear.py check --only=C1` once.
- Derive first, before code: the exponents of Y at the horizon for c ≠ −1 and at c = −1 (ρ_h = 0), which branches are regular there (in Kruskal coordinates, as #248 and #262 did), and the condition that admits every regular branch. State what #212's u = Y/ρ → 0 removes, and show that the new condition leaves the 19 members with c ≠ −1 unchanged before running them.
- Phases. Phase 1: the 20 members with `stability.py`'s equation and the new condition (acceptance items 1 and 2, #262's outgoing condition, Y_∞ by quadrature to 1e-20 with mpmath, and c₂ from #248's slice functional). Phase 2: #223's zero-charge c = −1 member with `bounce.py`. Phase 3: #232's 1D equation with M(x) as a source. If phase 1 is not finished in about 2.5 hours, stop and report what holds; later phases go to a follow-up.
- The wrong-exponent mutation must fire on the c = −1 count; each new check gets its own mutation.
- Files you may write: new `notes/black_universe/horizon_recount.md` (your note; the design is its opening section), `notes/black_universe/horizon_recount.py` and its `notes/black_universe/horizon_recount_output.txt`; one pointer line at the end of `linear.md`'s recommended task 5. Nothing else; the coordinator updates README.md at review. The raw folder is ~/out249/raw/I249-negative-mass-sprite2/ (README first: `# I249-negative-mass-sprite2: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/249); the coordinator moves it.
