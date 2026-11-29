# I401-mac: first-law bookkeeping along the stall of G (#401)

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, loaded), Mac runner `negative-mass-mac-i401-me`, 2026-11-29. Issue: https://github.com/nmoinvaz/negative-mass/issues/401 (the sister issue #447 is in `I447-mac`).
Code: negative-mass branch `wip/i401-first-law` (based on `wip/i400-chain-corner2` b99a9e3), `notes/wormhole_evolution/settled_mass_first_law.py` (8659fd0; imports #41's `settled_mass.py`, #253's `settled_mass_g.py`,
#267's `settled_mass_member.py` and #225's `throat_locus.py` unchanged; `CRIT`, `MUTATIONS` and every check are in the new file). Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, at most 2 processes, nice 10.
Inputs, read only: `I267-mac` (chains `runs/G_B0.1/h<h>/e<e>/chain/series.npz`, its departure states by #267's own reader), `I387-mac/runs/h<h>/grid/t<T>` (`member.json`, `series.npz`), `I400-mac/runs/h<h>/t<T>`.
**Stored runs only; nothing is evolved.** This README was written before any run of record (h = 0.01, 0.005) was analyzed. Before it were: the development sets at h = 0.02 (the stored `I267-mac/runs/G_B0.1/h0.02`,
`I387-mac/dev/runs/h0.02`, `I400-mac/dev/set_b/runs/h0.02`, 24 members, t_dep up to 42), the planted cases, and while planning I read two members' `member.json` at h = 0.005 (#387 t_dep = 26, #400 t_dep = 42) and
printed #267's `M_start` at h = 0.005; no decomposition or share was computed on a record before this file was committed.

## What is tested

The series of the Misner-Sharp mass on the apparent horizon M(x+), from the first trapped cell to the chain's limit, obeys the first law dM/dx+ = (r^2/2) e^f r_- (phi0_+^2 - phi1_+^2) along the horizon (#41's RC4).
Every stored chain of #267, #387 and #400 is split as

    M_end (plateau of the last 1.0 in x+) = M_start + I_flux + closure,      M_start = r_0 / 2   (r_0: areal radius of the first trapped cell, r_+ = 0 there)

and set against the mass of the static member at departure: M_th = r_th / 2, the member's mass function at its throat (p = 0; `tl.member_M` at r_th, checked as TH), and its asymptotic masses m_+, m_- (#225's `asym_masses`).
With u = M_start / r_th and phi = I_flux / M_start: M_end / r_th = u (1 + phi) up to the closure, so the slope of ln (M_end / r_th) in t_dep is the slope of ln u (**formation**: the mass at the first trapped cell) plus the slope of
ln (1 + phi) (**flux**: what the horizon accretes after it); and dM_end/dr_th = dM_start/dr_th + dI_flux/dr_th (+ closure). The issue's question: which part carries the falling M / r_th and the falling dM/dr_th.

Choices, each made before the runs of record:
- **Members.** #267: e = 3 .. 12 (ten stored; gating e = 7 .. 12, the six #267 gates; e = 3 .. 6 are read before the stall has settled and are supplementary, "nine" in the issue cannot be mapped to the ten stored
  chains); #387: grid arm t_dep = 22 .. 38 (nine) and the link member (supplementary); #400: t_dep = 36 .. 56 (11); at h = 0.01 and 0.005. Departure states: `member.json` (#387, #400: r_th, gamma_1, speed, t_dep),
  #267's reader (`states`: `settled_mass_member.derive`, #266's `member_at` at eps = 1e-3, #255's local slope). A member without a departure state (gamma_1 unreadable: #400 t_dep = 36 at h = 0.02 in development) keeps its
  first-law checks and is left out of the decomposition.
- **Own code for the flux.** The flux density and its trapezoid integral are this file's (`flux_dens`, `trap`); #41's `flux_integral` and #253's `flux_integral_g` are only the cross-check XFL. What the two share, recorded:
  the formula of the density and the stored arrays. The independent content of RC4 is the left side: M comes from r, e^f, r_+, r_- of the chain, the right side from phi_+.
- **Two decompositions.** (cell) the issue's: M_start at the first trapped cell and the whole-series flux after it. In development M_start of neighbouring members jitters by 3e-4 relative (the grid flags the first trapped
  cell within one cell, |dM/dx+| h) and the flux after it jitters the other way, so a share computed on it can be undetermined. (F = 2) the smooth split: M at the column where F = e^{-f} reaches 2 (interpolated linearly in ln F
  between the two columns) and the flux integral from there (the partial cell by the trapezoid on interpolated density), M_end = M_ref + I_late + closure. Both are computed for every member and every verdict.
- **Pool and windows.** The fall is read on the stall members t_dep = 30 .. 54 (#387's grid 30 .. 38, #400's 36 .. 56 restricted to <= 54; both sets at t_dep = 36, 38 enter), per h. `dM/dr_th` windows: a = t_dep 30 .. 38, b = 46 .. 54;
  the fall = slope(b) - slope(a), and the parts' shares of it.
- **Shares and the verdict rule** (declared, tested on planted data). Slopes by least squares (intercept free). Shares = a part's slope / the total slope. 1000 bootstrap resamples of the members (seed 12345; for dM/dr_th each window
  resampled separately, seed 12346) give the 5th and 95th percentiles of the formation share and the flux share. Verdict: **none** if |total slope| <= 3 sigma (OLS); **formation** if the 5th percentile of its share >= 0.6 and the
  95th percentile of the flux share <= 0.4; **flux** the mirror; **both** if both 5th percentiles >= 0.2 (and neither of the above); else **undetermined**. The answer to each of the two questions is the (cell) verdict if it is
  determined, else the (F = 2) verdict; if both are determined they must agree (VERDDEC). The closure must carry less than 0.15 of any slope (CLSH).
- **#267's departure states at e = 3 .. 6** are not meaningful as members (t_dep at its floor 6.0 for e = 3, 4); they enter the first-law checks and the tables, not the slopes (the slopes pool is #387 + #400 only; #267 e = 7 .. 12 is reported as its own range).

## Checks (all gating unless marked; ids carry [h] or [h,variant] in the output; bars from the development set at h = 0.02 where a number is given)

| id | what | bar | development value |
|---|---|---|---|
| PLF0 | exact Schwarzschild (M = 0.3) through #41's chain (`schw_planted`), h = 0.02, 0.01, 0.005: no flux, M_start = plateau = r_0/2 = 0.3 | max deviation 1e-4 (#41's PL1) | 7.5e-5 (h = 0.02) |
| PLF1 | the same series with a planted flux (phi_+ a Gaussian before F = 20 giving dM = -0.260 and a small one after it, dM = -1e-3; M(x+) the exact solution of dM/dx+ = f with r = 2M, DOP853 1e-12): the bookkeeping's whole-series integral equals the planted change of M and the first law closes | 1e-6 relative | 1.1e-9 |
| PLF2 | the split at F = 20 (I20, I_tail) equals the planted split | 1e-5 relative | 1.4e-7 |
| PLF3 | the plateau equals the planted M_end | 2.6e-6 | 7e-15 |
| PLF4 | planted narrow pulse (w = 0.15) at F = 2: the split at F = 2 (interpolated M_ref and I_late) equals the exact M(x_ref) and M_end - M(x_ref), second order in h | 1e-5, orders in (1.75, 2.25) | 2.9e-6, orders 1.95, 2.02 |
| PLF5 | the split column x_ref is the same point at h = 0.02, 0.01, 0.005 (not a grid column) | spread 5e-4 | 1.1e-4 (a cell of h = 0.02 is 2e-2) |
| PLS-A, -B, -C | planted members (13 values of t_dep, 30 .. 54) whose formation share of the fall of ln (M_end/r_th) is 1.07, 0, 0.54 (total slope -4.7e-5 per unit t_dep, the measured size): the verdict is formation, flux, both | exact | as stated |
| PLS-SH | the pipeline's shares equal the slopes of the planted ln u, ln (1 + phi) over the slope of ln (M_end/r_th) computed by numpy polyfit on the planted numbers | 1e-4 | 1.6e-7 |
| PLS-N1 | planted formation carries the slope, anticorrelated jitter 1e-4 in M_start / I_flux: still 'formation' | exact | formation (share 1.05 [0.90, 1.17]) |
| PLS-N2 | planted 0.54 / 0.46, jitter 3e-4: 'both' or 'undetermined', never 'formation' or 'flux' | as stated | undetermined |
| PLD | planted fall of dM/dr_th carried by the flux: verdict 'flux' and its share within 0.1 of 1 | as stated | share 1.000 |
| REPL | the plateau recomputed here equals `member.json` / #267's reader / #253's `summary_g` | 1e-12 | 0 |
| XFL | this file's flux integral equals #253's `flux_integral_g` (same formula, own trapezoid) | 1e-9 relative | 0 |
| **FL20** | first law from the first trapped cell to F = 20 (#41's RC4), every member (#267 e = 7 .. 12 gating) | **2e-2** (the issue's) | 5.2e-4 |
| **FLALL** | first law over the whole series, M_last - M_start against the integral, every member | **2e-2** | 8.4e-4 |
| CLOS | the settled mass is M_start + I_flux: abs(plateau - M_start - I_flux) | 1.5e-4 | 1.21e-4 (h = 0.02; second order in h) |
| MCELL | M_start equals the cell-centered mass r (1 + 2 e^f r_+ r_-)/2 of the first cell | 1e-4 relative | 3.3e-5 |
| TH | `tl.member_M` at r_th (+1e-9) equals r_th / 2 (the member's mass at its throat) | 1e-4 relative | 1e-9 |
| HX | M_start and I_flux of the same member at the two h | 3e-4 each (a cell of the coarser h times the flux density 8.5e-3 at formation, times 3.5) | (development: the h = 0.02 members as their own twin h = 0.01: 0; with `hdiff_scale` 5e-4) |
| CLSH | closure share of the slope of ln (M/r_th) and of the fall of dM/dr_th | 0.15 | 0.096 .. 0.111 (h = 0.02) |
| VERDDEC | the (cell) and (F = 2) verdicts, where both are determined, agree | as stated | undetermined / flux |
| VERDH | the two h: determined verdicts agree; for (F = 2) the shares of the ratio agree within 0.1 | as stated | (one h in development) |

**Not gating, reported:** the table of M_start against M_th = r_th / 2, m_+, m_- per t_dep (the issue's second item), the other ranges (#267 e = 7 .. 12, #387 22 .. 38, #400 38 .. 54, #387 30 .. 38), the shares and their intervals.
**The answer** is the verdict above, read from the output of record, not a pass or fail: the acceptance of the issue is FL20 and FLALL (gating) and the table and verdicts (reported).

## Mutations (`--mutate=NAME`; each computed in the development set (h = 0.02, with the twin h = 0.01 for HX) before it was declared; ids as in the output without [h])

Ids in the output carry [h] (or [h,variant]); the sets below drop it. Computed with `scripts/verify_muts.py` on the final code in `dev/mut3/` (baseline: 36 checks, none failing); `dev/mut2/` (before PLF5, `ref_off` fired nothing)
and `dev/mut_first_code/` (first code: `slope_x` fired only PLS-N1 and was replaced by `pair_off`) are kept. A mutation is declared only with an effect that was computed.

| mutation | what it breaks | checks that fail (the declared set) |
|---|---|---|
| `flux_sign` | the flux density has the wrong sign | CLOS, CLSH, FL20, FLALL, PLD, PLF1, PLF2, PLF4, PLS-B, PLS-C, PLS-SH, XFL |
| `flux_scale` | the flux density scaled by 1.03 | CLOS, CLSH (cell only), FL20, FLALL, PLF1, PLF2, PLF4, PLS-SH, XFL |
| `start_shift` | M_start read one column after the first trapped cell | XFL only (the first law is a differential identity: a shifted start moves M_start and I_flux together; only #253's integral from the first cell disagrees) |
| `cut_off` | the split at F = 200 instead of 20 | PLF2 only (the planted split) |
| `plat_window` | the plateau over the last 0.5 of x+ instead of 1.0 | REPL only |
| `pair_off` | the flux of the neighbouring member paired with each M_start in the shares | CLSH, PLS-B, PLS-C, PLS-SH |
| `share_swap` | the formation and flux shares exchanged | PLD, PLS-A, PLS-B, PLS-N1 |
| `ref_off` | the F = 2 split taken at the column below, no interpolation | PLF5 only (PLF4 compares M_ref with the exact M at the x_ref it is given: blind to where x_ref is) |
| `th_off` | the member's mass function read 1 % outside the throat | TH |
| `hdiff_scale` | the second h's M_start scaled by 1.001 (development: the twin) | HX, MCELL (second h), XFL (second h) |

Blind spots, kept: no mutation fires VERDDEC or VERDH (one h in development; the verdict rule itself is exercised by PLS-A .. N2 and PLD), and `flux_scale` leaves CLSH[2] and the PLS-A, -B, -C verdicts as they are.
`scripts/declared_i401.json` holds the sets for `verify_muts.py --declared`.

## Development findings (h = 0.02, not runs of record)

Not runs of record; the h = 0.02 stored runs (24 members, t_dep up to 42), with the h = 0.02 members as their own twin h = 0.01 (so HX is 0 by construction) and the planted cases.
- All 36 checks pass: FL20 5.2e-4, FLALL 8.4e-4 (bar 2e-2), closure 1.21e-4, MCELL 3.3e-5, TH 1e-9, REPL and XFL 0 (they share the formula and the arrays, recorded above).
- The first trapped cell sits at r_0 / r_th = 0.988 (M_start - r_th / 2 = -0.006, -1.2 %); the cell shares of the fall are undetermined (formation +2.19 [-0.37, +6.18]), the F = 2 split reads flux (formation -0.37 [-0.50, -0.18],
  flux +1.28 [+1.12, +1.52]) for the slope of ln (M_end / r_th) = -4.9e-5 +- 4.3e-6 per unit t_dep over t_dep 30 .. 42. The dM/dr_th windows (a = 30 .. 38, b = 46 .. 54) are empty at h = 0.02 (no t_dep > 42).
  These are development readings on seven members; the verdicts of record are those of the runs below.
- The closure is 0.10 .. 0.11 of the slope of ln (M / r_th) in development (second order in h); CLSH bar 0.15 and CLOS bar 1.5e-4 are set from it (declared before the records).

## Runs of record

`python settled_mass_first_law.py states --hs=0.01,0.005 --out=states_records.json` (#267's and #266's departure states by their own readers; 20 s per h), then
`python settled_mass_first_law.py analyze --states=states_records.json --hs=0.01,0.005 --out=DIR --cache=masses_cache.json` from `notes/wormhole_evolution` (exit 1 if a gating check fails; output `settled_mass_first_law_output.txt`).
`DIR/first_law_members.json` feeds `plot_settled_mass_first_law.py` (this folder, with the vendored `data_graphs.py`).

## Results (runs of record, 2026-11-29)

| step | command (from `notes/wormhole_evolution`) | exit | output |
|---|---|---|---|
| states | `settled_mass_first_law.py states --hs=0.01,0.005 --out=runs/records/states_records.json` | 0 | `logs/states_records.log` (30 entries) |
| analyze | `settled_mass_first_law.py analyze --states=runs/records/states_records.json --hs=0.01,0.005 --out=runs/records --cache=runs/records/masses_cache.json` | **1** (HX) | `logs/analyze_records.log` = `settled_mass_first_law_output.txt` in the code repo; 36 checks, 35 pass, 1 fails, 8 s |
| figure | `plot_settled_mass_first_law.py runs/records/first_law_members.json settled_mass_first_law.svg` | 0 | `settled_mass_first_law.svg`, `logs/plot_records.log` (the table) |

Code: negative-mass `wip/i401-first-law` 8659fd0 (driver), bd5c7a4 (note, output, figure). The records were read after this README's first commit (e1b44dac); nothing in `CRIT` or the checks changed after it.

- **Answer:** the falling M_end / r_th (slope -5.9e-5 per unit t_dep, t_dep 30 .. 54) is carried by the flux accreted after formation: flux share +0.96 [+0.89, +1.08] at F = 2, +1.14 .. +1.21 at the first trapped cell (formation -0.14 .. -0.21 and +0.04 [-0.07, +0.12]); both h. M_start = r_th / 2 - 0.0052 (u = 0.4950 flat).
  The falling dM_end / dr_th (0.2296 -> 0.2241 at h = 0.005) is undetermined at the first trapped cell and on M at F = 2 (share +2.3) with the later flux opposing (-1.3).
- **First law:** FL20 1.25e-4 (h = 0.01), 3.07e-5 (0.005); FLALL 2.09e-4, 4.9e-5; bar 2e-2. CLOS 3.0e-5, 6.9e-6.
- **HX fails** (4.4e-4, 4.3e-4 against 3e-4): the first trapped column is 0.03 .. 0.09 in x+ away at the other h in 15 of 31 members (the README's "within one cell" is wrong at the records); M_start and I_flux change oppositely, their sum by <= 2e-5.
  Not changed, reported on the issue.
- Development before the records: `dev/mut_first_code`, `dev/mut2` (before PLF5), `dev/mut3` (the declared sets), `dev/mut_declared` (declared-vs-fired on the committed code).

