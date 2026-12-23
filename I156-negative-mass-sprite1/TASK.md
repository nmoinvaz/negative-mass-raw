You are a task agent running on a Fly sprite for the negative-mass coordinator. You have no GitHub credentials: commit nothing, push nothing, post nothing. Your worktree is ~/w156 (a checkout of nmoinvaz/negative-mass main at ac89af8); write only the files named below. Read AGENTS.md in the worktree first and follow it: status words (proved, checked symbolically, certified, conditional, conjecture, numerical evidence), every check can fail (each script has a --mutate= option you run once and watch exit non-zero), planted truth before real data, discrepancies reported and not quietly fixed, no sentence calling a result new or first, quoted numbers come from a committed file, and a validation script exits non-zero when its check fails. Python is ~/venv/bin/python (numpy, scipy, sympy, mpmath). Use at most 4 processes, under nice -n 10, OMP_NUM_THREADS=1. This machine is slow: keep each run under about 20 minutes. Stop at 3 hours of work. Do not name AI tools or models in any file. Nothing stops a process because of its memory use; report the peak of each sympy elimination.

Write the design first, as the opening section of notes/warp/he_accel_d0.md, before any run of record, and save a copy of it as ~/out156/DESIGN.md at that moment, so the coordinator can see it predates the runs.

End by writing ~/out156/REPORT.md: the answer first, then a table of the acceptance criteria with each result, the commands you ran with their exit codes, what failed or disagrees, and recommended follow-ups (any hand-proved lemma worth formalizing in Lean can be listed for #135). The coordinator reviews your diff and report, commits, and posts on the issue.

The issue, verbatim:

# Decide the Hawking–Ellis type on D = 0 of the accelerating bubble

**What.** Decide the Hawking–Ellis type on the surface D = 0 of the accelerating bubble of #73 ([notes/warp/he_accel.md](https://github.com/nmoinvaz/negative-mass/blob/main/notes/warp/he_accel.md)). Extend #72's classification of D = 0 ([notes/warp/he_surface.md](https://github.com/nmoinvaz/negative-mass/blob/main/notes/warp/he_surface.md): Type I exactly on T1–T3, the Type III set of #102, Type II elsewhere). The accelerating block differs from #64's only in p and h (he_accel.md, Lemma T).

**Why.** #73 decides D = 0 only at v_s = 0 (Type I) and on the axis (D < 0 wherever v_s f′ ≠ 0). Elsewhere it is open which of Types I, II and III occur on D = 0. For the tanh wall at constant speed the Type I set on D = 0 is empty (#72, he_tanh_bound.md). Whether acceleration creates Type I points there is not known.

**Acceptance (each can fail).**
- The Type I conditions on D = 0 off the axis and off v_s = 0, in closed form in (v, α, u, f, f′, f″, r, c), from the rank test applied symbolically. At α = 0, u = v they reduce to #72's T1–T3.
- Planted Type I, II and III blocks of the shifted form run through the same code path and get their type, and a control that breaks the rank test fails.
- For the tanh wall at Le's and Rodal's parameters: whether D = 0 has Type I points for some (v, α, u), with its status word.

**Files.** New: `notes/warp/he_accel_d0.py`, its output and `notes/warp/he_accel_d0.md`. Read: `notes/warp/he_accel.*`, `notes/warp/he_surface.*`, `notes/warp/he_type3.md`, `notes/warp/he_tanh_bound.md`.

**Depends on.** #72, #73.



Notes for this run:

Where it stands:
- #72 classified the constant-speed tanh wall's surface D = 0 (`notes/warp/he_surface.md`): Type I exactly on T1–T3, the Type III set of #102 (`he_type3.md`), Type II elsewhere. For the tanh wall the Type I set on D = 0 is empty (#132, `he_tanh_bound.md`, certified in Lean as `tanh_wall_no_typeI`).
- #73 (`notes/warp/he_accel.md`) treated the accelerating bubble. Its block differs from #64's only in p and h (Lemma T, checked symbolically: R(v, u, α) − R(v, v, 0) = ΔT_x(E₀₀ − E₁₁) − ½ΔT_ρ(E₁ρ + E_ρ1)). The type is decided by the discriminant D and, on D = 0, by the rank test (`he_type.md`'s classification lemma). #73 decided D = 0 only at v_s = 0 (Type I) and on the axis (D < 0 wherever v_s f′ ≠ 0).
- Open: off the axis and off v_s = 0, which of Types I, II and III occur on D = 0, and whether acceleration creates Type I points there for the tanh wall.

What to do:
1. The design (above): the variables (v, α, u, f, f′, f″, r, c), the route (the rank test of `he_type.md` applied symbolically on D = 0, as `he_surface.py` did for #72), the planted blocks, the controls and their mutations, and what "decided" means at Le's and Rodal's parameters.
2. Derive the Type I conditions on D = 0 off the axis and off v_s = 0 in closed form, and check with sympy that at α = 0, u = v they reduce to #72's T1–T3 exactly. Do the same for the Type III conditions against #102's E1 = E2 = 0, b + a u ≠ 0, if the route gives them.
3. Controls through the same code path: planted Type I, II and III blocks of the shifted form get their type; a mutation that breaks the rank test (for example labelling every D = 0 tensor Type II, as `he_accel.py`'s `no-rank` does) fails a check; a sign mutation of the ΔT_ρ term fails the reduction to T1–T3.
4. For the tanh wall at Le's (σ = 8, R_b = 1) and Rodal's (σ = 4, R_b = 5) parameters: decide whether D = 0 has Type I points for some (v, α, u), with its status word. If a proof is reached by hand (as `he_tanh_bound.md` did for constant speed), mark the steps *proved* and check each identity symbolically. If only a numerical search is possible, say so and give its coverage; an interval-arithmetic statement is *certified* only with its trusted code named.
5. Add a dated pointer under `he_accel.md`'s Answer. Change nothing else there.

Read first: `notes/warp/he_accel.md` in full (Lemma T, the discriminant, the map, the checks), `he_surface.md` (T1–T3 and how the rank test was applied), `he_type.md` (the classification lemma), `he_type3.md` section 1, `he_tanh_bound.md` (the constant-speed proof); `he_accel.py` and `he_surface.py`. Related closed issues (their texts are in these notes): #64, #72, #73, #102, #132, #133 (classifications), #134, #174 (Lean lemmas). #137 (the Type III count along the speed at constant speed) runs elsewhere at the same time; it is not this task.

Files you may write: new `notes/warp/he_accel_d0.md`, `notes/warp/he_accel_d0.py` and its `notes/warp/he_accel_d0_output.txt`; the dated pointer in `notes/warp/he_accel.md`. The raw folder is ~/out156/raw/I156-negative-mass-sprite1/ (README first: `# I156-negative-mass-sprite1: <what it holds>`, then the machine and the issue URL https://github.com/nmoinvaz/negative-mass/issues/156); the coordinator moves it. Do not write `__pycache__/` into the worktree (run with PYTHONDONTWRITEBYTECODE=1).
